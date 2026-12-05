const header = document.querySelector(".header");

if ("ResizeObserver" in window) {
  const headerSize = new ResizeObserver(() => {
    const height = header.getBoundingClientRect().height;
    document.documentElement.style.setProperty("--header-height", `${height}px`);
  });
  headerSize.observe(header);
}

const filters = document.querySelector("[data-filter]");
const cards = Array.from(document.querySelectorAll("[data-category]"));
const status = document.querySelector("[data-archive-status]");

if (filters && status && cards.length) {
  const buttons = Array.from(filters.querySelectorAll("button[data-filter-value]"));

  function selectCategory(selected) {
    const category = selected.dataset.filterValue;
    for (const button of buttons) {
      button.setAttribute("aria-pressed", String(button === selected));
    }
    let visibleCount = 0;
    for (const card of cards) {
      card.hidden = category !== "all" && card.dataset.category !== category;
      if (!card.hidden) visibleCount += 1;
    }
    status.textContent = status.dataset.message.replace("{count}", String(visibleCount));
  }

  for (const button of buttons) {
    button.addEventListener("click", () => selectCategory(button));
  }
  filters.hidden = false;
}
