const root = document.documentElement;
const themeKey = "portfolio-theme";

try {
  if (localStorage.getItem(themeKey) === "dark") root.dataset.theme = "dark";
} catch {
  // The default still works when storage is unavailable.
}

document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.querySelector("[data-theme-toggle]");

  function updateLabel() {
    const label = root.dataset.theme === "dark" ? toggle.dataset.toLight : toggle.dataset.toDark;
    toggle.setAttribute("aria-label", label);
    toggle.title = label;
  }

  toggle.addEventListener("click", () => {
    const theme = root.dataset.theme === "dark" ? "light" : "dark";
    root.dataset.theme = theme;
    updateLabel();
    try {
      localStorage.setItem(themeKey, theme);
    } catch {
      // Keep the selected theme on this page even if it cannot be saved.
    }
  });

  updateLabel();
  toggle.hidden = false;
});
