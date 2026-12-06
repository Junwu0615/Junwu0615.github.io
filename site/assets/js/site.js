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
const disclosure = document.querySelector("[data-archive-disclosure]");

if (filters && status && disclosure && cards.length) {
  const buttons = Array.from(filters.querySelectorAll("button[data-filter-value]"));
  let category = "all";
  let expanded = false;

  function renderArchive() {
    const showAll = category === "all";
    for (const button of buttons) {
      button.setAttribute("aria-pressed", String(button.dataset.filterValue === category));
    }
    let visibleCount = 0;
    for (const card of cards) {
      const visible = showAll
        ? expanded || card.hasAttribute("data-archive-priority")
        : card.dataset.category === category;
      card.hidden = !visible;
      if (!card.hidden) visibleCount += 1;
    }
    disclosure.hidden = !showAll;
    disclosure.setAttribute("aria-expanded", String(expanded));
    disclosure.textContent = expanded ? disclosure.dataset.collapseLabel : disclosure.dataset.expandLabel;
    status.textContent = status.dataset.message.replace("{count}", String(visibleCount));
  }

  for (const button of buttons) {
    button.addEventListener("click", () => {
      if (category !== button.dataset.filterValue) {
        category = button.dataset.filterValue;
        expanded = false;
        renderArchive();
      }
    });
  }
  disclosure.addEventListener("click", () => {
    expanded = !expanded;
    renderArchive();
  });
  renderArchive();
  filters.hidden = false;
}
