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
	}

	if (window.document$)
		window.document$.subscribe(highlightDiagrams)
	else
		document.addEventListener("DOMContentLoaded", () => highlightDiagrams(document))
})()
