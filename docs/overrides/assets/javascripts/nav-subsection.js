const navToggles = Array.from(document.querySelectorAll(".md-nav__toggle"));

const syncNavToggle = toggle => {
	const label = document.getElementById(`${toggle.id}_label`);

	if (label) {
		label.setAttribute("aria-expanded", String(toggle.checked));
	}
};

navToggles.forEach(toggle => {
	toggle.addEventListener("change", () => {
		if (toggle.checked) {
			navToggles.forEach(other => {
				if (other !== toggle && other.checked) {
					other.checked = false;
					syncNavToggle(other);
				}
			});
		}

		syncNavToggle(toggle);
	});

	syncNavToggle(toggle);
});

document.addEventListener("click", event => {
	navToggles.forEach(toggle => {
		if (!toggle.checked) {
			return;
		}

		const item = toggle.closest(".md-nav__item--nested");

		if (item && !item.contains(event.target)) {
			toggle.checked = false;
			syncNavToggle(toggle);
		}
	});
});

document.addEventListener("keydown", event => {
	if (event.key !== "Escape") {
		return;
	}

	navToggles.forEach(toggle => {
		if (toggle.checked) {
			toggle.checked = false;
			syncNavToggle(toggle);
		}
	});
});
