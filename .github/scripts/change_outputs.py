"""Generate the outputs consumed by the pull request workflow."""

import json
import os
from pathlib import Path


def main() -> None:
	event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
	event_name = os.environ["GITHUB_EVENT_NAME"]
	action = event.get("action")
	label_event = event_name == "pull_request" and action in {"labeled", "unlabeled"}
	labels = {
		item["name"]
		for item in event.get("pull_request", {}).get("labels", [])
		if isinstance(item, dict) and isinstance(item.get("name"), str)
	}

	if label_event:
		changes = {
			"code": bool(labels & {"source", "tests"}),
			"config": bool(labels & {"configuration", "dependencies"}),
			"docs": "documentation" in labels,
			"workflow": "github_actions" in labels,
			"codeql-actions": "github_actions" in labels,
			"codeql-python": bool(labels & {"source", "tests"}),
			"codeql-common": "github_actions" in labels,
		}
	else:
		changes = {
			name: os.environ[f"FILTER_{name.upper().replace('-', '_')}"] == "true"
			for name in (
				"code",
				"config",
				"docs",
				"workflow",
				"codeql-actions",
				"codeql-python",
				"codeql-common",
			)
		}

	run_all = event_name in {"schedule", "workflow_dispatch"} or (
		label_event and "run-all" in labels
	)
	languages = []
	if run_all or changes["codeql-actions"] or changes["codeql-common"]:
		languages.append({"language": "actions"})
	if run_all or changes["codeql-python"] or changes["codeql-common"]:
		languages.append({"language": "python"})

	outputs = {
		**{name: str(value).lower() for name, value in changes.items()},
		"codeql-matrix": json.dumps(languages),
		"has-codeql": str(bool(languages)).lower(),
		"run-all": str(run_all).lower(),
	}
	with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
		output.writelines(f"{name}={value}\n" for name, value in outputs.items())


if __name__ == "__main__":
	main()
