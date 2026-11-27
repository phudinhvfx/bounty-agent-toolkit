// main.js — wire up the site: navigation, headline figures, catalogue.
//
// One job: make every control on every page do what it says. Each
// section runs only when its elements exist on the current page, so the
// same file can load on all three pages. All data comes from data.js;
// nothing is fetched over the network, so the site works offline.

function setActiveNav() {
  const page = location.pathname.split("/").pop() || "index.html";
  document.querySelectorAll("nav a").forEach((a) => {
    const target = a.getAttribute("href") || "";
    if (target === page || (page === "index.html" && target === "index.html")) {
      a.setAttribute("aria-current", "page");
    }
  });
}

function renderKpis() {
  const grid = document.getElementById("kpi-grid");
  if (!grid || typeof LIBRARY_KPI === "undefined") return;
  const k = LIBRARY_KPI;
  const cards = [
    ["Volumes in the collection", k.volumes.toLocaleString("en-US")],
    ["Registered members", k.members.toLocaleString("en-US")],
    ["Checkouts in " + k.year, k.checkouts2025.toLocaleString("en-US")],
    ["New arrivals in " + k.year, String(k.newArrivals)],
  ];
  grid.innerHTML = cards
    .map(
      ([label, value]) =>
        `<div class="kpi"><div class="kpi-value">${value}</div>` +
        `<div class="kpi-label">${label}</div></div>`,
    )
    .join("");
  const note = document.getElementById("kpi-source");
  if (note) note.textContent = `Source: ${k.source}, ${k.year}.`;
}

function renderTopBorrowed() {
  const list = document.getElementById("top-borrowed");
  if (!list || typeof BOOKS === "undefined") return;
  const top = [...BOOKS].sort((a, b) => b.borrowed - a.borrowed).slice(0, 3);
  list.innerHTML = top
    .map(
      (b, i) =>
        `<li><span class="rank">${i + 1}</span> <strong>${b.title}</strong> ` +
        `by ${b.author} — ${b.borrowed} checkouts in ${b.year}</li>`,
    )
    .join("");
}

function renderCatalogue() {
  const body = document.getElementById("catalogue-body");
  const search = document.getElementById("catalogue-search");
  const category = document.getElementById("catalogue-category");
  const count = document.getElementById("catalogue-count");
  if (!body || typeof BOOKS === "undefined") return;

  let sortKey = "borrowed";
  let sortDesc = true;

  function visibleRows() {
    const q = (search ? search.value : "").trim().toLowerCase();
    const cat = category ? category.value : "all";
    let rows = BOOKS.filter(
      (b) =>
        (cat === "all" || b.category === cat) &&
        (q === "" ||
          b.title.toLowerCase().includes(q) ||
          b.author.toLowerCase().includes(q)),
    );
    rows = [...rows].sort((a, b) => {
      const av = a[sortKey];
      const bv = b[sortKey];
      const cmp = typeof av === "number" ? av - bv : String(av).localeCompare(String(bv));
      return sortDesc ? -cmp : cmp;
    });
    return rows;
  }

  function draw() {
    const rows = visibleRows();
    body.innerHTML = rows
      .map(
        (b) =>
          `<tr><td>${b.title}</td><td>${b.author}</td>` +
          `<td>${b.published}</td><td>${b.category}</td>` +
          `<td>${b.copies}</td><td>${b.borrowed}</td></tr>`,
      )
      .join("");
    if (count) {
      count.textContent =
        `Showing ${rows.length} of ${BOOKS.length} featured titles` +
        ` (source: ${BOOKS[0].source}, ${BOOKS[0].year}).`;
    }
  }

  document.querySelectorAll("[data-sort]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const key = btn.getAttribute("data-sort");
      if (key === sortKey) {
        sortDesc = !sortDesc;
      } else {
        sortKey = key;
        sortDesc = key === "borrowed";
      }
      draw();
    });
  });
  if (search) search.addEventListener("input", draw);
  if (category) category.addEventListener("change", draw);
  draw();
}

function renderHours() {
  const body = document.getElementById("hours-body");
  if (!body || typeof OPENING_HOURS === "undefined") return;
  body.innerHTML = OPENING_HOURS.map(
    (h) => `<tr><td>${h.days}</td><td>${h.hours}</td></tr>`,
  ).join("");
}

function drawChart() {
  const canvas = document.getElementById("monthly-chart");
  if (!canvas || typeof MONTHLY_CHECKOUTS_2025 === "undefined") return;
  drawMonthlyChart(canvas, MONTHLY_CHECKOUTS_2025);
  const note = document.getElementById("chart-source");
  if (note) {
    note.textContent =
      "Checkouts per month, 2025. Source: Monthly circulation report, 2025.";
  }
}

document.addEventListener("DOMContentLoaded", () => {
  setActiveNav();
  renderKpis();
  renderTopBorrowed();
  renderCatalogue();
  renderHours();
  drawChart();
  const year = document.getElementById("footer-year");
  if (year) year.textContent = String(new Date().getFullYear());
});
