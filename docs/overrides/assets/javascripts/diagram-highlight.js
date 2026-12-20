(() => {
	function highlightDiagrams(root) {
		root.querySelectorAll(".md-typeset .highlight > pre > code").forEach(code => {
			const source = code.textContent

			if (!/[↓↑←→↔]/.test(source))
				return

			const block = code.closest(".highlight")
			block.classList.add("ascii-diagram")

			const fragment = document.createDocumentFragment()
			const tokenPattern = /[↓↑←→↔]|[A-Za-z_]\w*(?=\()|\b\d+(?:\.\d+)?\b/g
			let previousIndex = 0

			for (const match of source.matchAll(tokenPattern)) {
				fragment.append(source.slice(previousIndex, match.index))

				const token = document.createElement("span")
				const value = match[0]
				token.className = /[↓↑←→↔]/.test(value)
					? "ascii-diagram__arrow"
					: /^\d/.test(value)
						? "ascii-diagram__number"
						: "ascii-diagram__function"
				token.textContent = value
				fragment.append(token)
				previousIndex = match.index + value.length
			}

			fragment.append(source.slice(previousIndex))
			code.replaceChildren(fragment)
		})

		layoutHomepageExample(root)
	}

	function layoutHomepageExample(root) {
		const heading = root.querySelector(".doc-module h2[id$='--example']")

		if (!heading || heading.parentElement.querySelector(".pipeline-example-layout"))
			return

		const codeBlock = heading.nextElementSibling
		const diagramBlock = Array.from(heading.parentElement.children).find(element =>
			element.classList.contains("ascii-diagram")
		)

		if (!codeBlock?.classList.contains("highlight") || !diagramBlock)
			return

		const description = Array.from(heading.parentElement.children).find(element =>
			element.tagName === "P" && element.textContent.includes("flows through each step")
		)
		const layout = document.createElement("div")
		const codePanel = document.createElement("div")
		const diagramPanel = document.createElement("div")
		layout.className = "pipeline-example-layout"
		codePanel.className = "pipeline-example-layout__code"
		diagramPanel.className = "pipeline-example-layout__diagram"
		codeBlock.before(layout)
		layout.append(codePanel, diagramPanel)
		codePanel.append(codeBlock)

		if (description)
			diagramPanel.append(description)

		diagramPanel.append(diagramBlock)
	}

	if (window.document$)
		window.document$.subscribe(highlightDiagrams)
	else
		document.addEventListener("DOMContentLoaded", () => highlightDiagrams(document))
})()
