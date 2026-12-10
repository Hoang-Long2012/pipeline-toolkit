from datetime import datetime
from importlib import import_module
from importlib.metadata import version
from inspect import getdoc
from pathlib import Path
from pkgutil import walk_packages
import re

from jinja2 import pass_context
from justhtml import JustHTML
from pygments.formatters import HtmlFormatter
from pygments.token import Token
from zoneinfo import ZoneInfo

try:
	import tomllib
except ModuleNotFoundError:
	import tomli as tomllib


def on_env(env, config, files):
	@pass_context
	def render_template(context, source):
		template = env.from_string(source)
		return template.render(context.get_all())

	env.filters["render_template"] = render_template
	return env


def generate_pygments_css(config):
	path = Path(config["docs_dir"]) / "overrides/assets/stylesheets/pygments.css"

	styles = (
		("default", "github-light"),
		("slate", "github-dark"),
	)

	with path.open("w", encoding="utf-8") as file:
		for scheme, style in styles:
			formatter = HtmlFormatter(style=style)
			selector = f'body[data-md-color-scheme="{scheme}"] .highlight'

			file.write(formatter.get_style_defs(selector) + "\n")

			foreground = formatter.style.style_for_token(Token.Text)["color"]
			background = (
				"var(--md-code-bg-color)"
				if scheme == "default"
				else formatter.style.background_color
			)

			file.write(
				f'body[data-md-color-scheme="{scheme}"] '
				f'.md-typeset :not(pre) > code {{\n'
				f'	  color: #{foreground};\n'
				f'	  background-color: {background};\n'
				f'}}\n'
			)

			file.write(
				f'body[data-md-color-scheme="{scheme}"] '
				f'.highlight pre {{\n'
				f'	  background-color: transparent;\n'
				f'}}\n'
			)

def on_config(config):
	generate_pygments_css(config)
	path = Path("pyproject.toml")
	with path.open("rb") as file:
		data = tomllib.load(file)
	keywords = data["project"].get("keywords")
	if not keywords:
		keywords = None
	now = datetime.now(ZoneInfo("Asia/Ho_Chi_Minh"))
	config["site_description"] = data["project"]["description"]
	config["site_author"] = data["project"]["authors"][0]["name"]
	if keywords:
		config["site_keywords"] = keywords
	config["extra"]["package_name"] = data["project"]["name"]
	config["extra"]["version"] = version("pipeline-toolkit")
	config["extra"]["material_version"] = version("mkdocs-material")
	config["extra"]["copyright_year"] = now.strftime("%Y")
	config["extra"]["deployment_date"] = now.strftime("%Y-%m-%d")
	config["extra"]["deployment_time"] = now.strftime("%H:%M")
	api_section = {
		"API": {
			Path(api_file).stem: str(Path(api_file).relative_to(config["docs_dir"]))
			for api_file in sorted(Path(f"{config['docs_dir']}/api").glob("*.md"))
		}
	}
	nav = config["nav"]
	changelog_index = next(
		(index for index, item in enumerate(nav) if isinstance(item, dict) and "Changelog" in item),
		len(nav),
	)
	nav.insert(changelog_index, api_section)
	return config


def on_nav(nav, config, files):
	for item in nav:
		if not item.is_section:
			continue
		if item.title == "Guides":
			item.icon = "material/book-open-page-variant"
		elif item.title == "API":
			item.icon = "material/library"

	return nav


def on_pre_build(config):
	root = Path(config["config_file_path"]).parent
	docs_dir = Path(config["docs_dir"])

	changelog_src = root / "CHANGELOG.md"
	changelog_dest = docs_dir / "changelog.md"
	if changelog_src.exists():
		content = (
			"---\n"
			"icon: material/history\n"
			"hide:\n"
			"  - toc\n"
			"---\n\n"
			+ changelog_src.read_text(encoding="utf-8")
		)
		if not changelog_dest.exists() or changelog_dest.read_text(encoding="utf-8") != content:
			changelog_dest.write_text(content, encoding="utf-8")

	contributing_src = root / "CONTRIBUTING.md"
	contributing_dest = docs_dir / "contributing.md"
	if contributing_src.exists():
		content = (
			"---\n"
			"icon: material/source-pull\n"
			"---\n\n"
			+ contributing_src.read_text(encoding="utf-8")
		)
		if not contributing_dest.exists() or contributing_dest.read_text(encoding="utf-8") != content:
			contributing_dest.write_text(content, encoding="utf-8")


def find_api(package, name):
	if name in getattr(package, "__all__", ()):
		api = getattr(package, name, None)
		if api is not None:
			return api

	for info in walk_packages(package.__path__, package.__name__ + "."):
		module = import_module(info.name)
		api = getattr(module, name, None)

		if api is not None:
			return api

def on_page_markdown(markdown, page, config, files):
	if not page.file.src_uri.startswith("api/"):
		return markdown

	if "description" in page.meta:
		return markdown

	package = import_module("pipeline")
	name = Path(page.file.src_uri).stem
	api = find_api(package, name)

	if api is None:
		return markdown

	module_name = getattr(api, "__module__", None)
	if module_name is None:
		return markdown

	module = import_module(module_name)
	docstring = getdoc(module)

	if docstring:
		summary = docstring.split("\n\n", 1)[0]
		page.meta["description"] = " ".join(summary.split())

	return markdown


def on_post_page(output, page, config):
	doc = JustHTML(output, sanitize=False)
	return doc.to_html(pretty=True, indent_size=2) + "\n"


def on_post_build(config):
	site_dir = Path(config["site_dir"])
	error_page = site_dir / "404.html"

	if not error_page.exists():
		return

	content = error_page.read_text(encoding="utf-8")

	for attribute in ("href", "src"):
		content = re.sub(
			rf'({attribute}=")([^"/#][^\"]*)"',
			lambda match: f'{match.group(1)}/{match.group(2)}"',
			content,
		)

	error_page.write_text(content, encoding="utf-8")
