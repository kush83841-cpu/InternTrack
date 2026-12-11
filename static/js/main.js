document.addEventListener("DOMContentLoaded", () => {
    const navToggle = document.querySelector(".nav-toggle");
    const navLinks = document.querySelector(".nav-links");

    if (!navToggle || !navLinks) {
        return;
    }

    const closeNavigation = () => {
        navLinks.classList.remove("open");
        navToggle.setAttribute("aria-expanded", "false");
        navToggle.setAttribute("aria-label", "Open navigation");
    };

    navToggle.addEventListener("click", () => {
        const isOpen = navLinks.classList.toggle("open");

        navToggle.setAttribute("aria-expanded", String(isOpen));
        navToggle.setAttribute(
            "aria-label",
            isOpen ? "Close navigation" : "Open navigation"
        );
    });

    navLinks.querySelectorAll("a").forEach((link) => {
        link.addEventListener("click", closeNavigation);
    });

    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape") {
            closeNavigation();
        }
    });
});

const resumeFileInput = document.querySelector('input[type="file"]');

if (resumeFileInput) {
    const selectedFileName = document.createElement('p');
    selectedFileName.className = 'selected-file-name';
    resumeFileInput.insertAdjacentElement('afterend', selectedFileName);

    resumeFileInput.addEventListener('change', () => {
        if (resumeFileInput.files.length > 0) {
            selectedFileName.textContent =
                'Selected file: ' + resumeFileInput.files[0].name;
        } else {
            selectedFileName.textContent = '';
        }
    });
}