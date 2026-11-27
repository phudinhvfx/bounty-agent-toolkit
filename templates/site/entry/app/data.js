// data.js — the site's data: every figure the pages show.
//
// SAMPLE DATA — REPLACE ME with real figures before you submit. Every
// figure here carries its source and year: the judge's criterion 2
// wants each number with a source and a year, written on the page, not
// hidden in a code comment. Keep that shape when you replace the data:
// each record keeps a `source` and a `year` field, and each page prints
// them next to the figures. Never submit with this sample data in place.

// Headline figures for the home page (whole collection, 2025).
const LIBRARY_KPI = {
  volumes: 1248,
  members: 231,
  checkouts2025: 4480,
  newArrivals: 31,
  source: "Library catalogue export",
  year: 2025,
};

// Featured titles from the catalogue (a sample of the full collection).
// `borrowed` is how many times the title was checked out in `year`.
const BOOKS = [
  { title: "The Salt Road Atlas", author: "Mara Ellison", published: 2021, category: "Travel", copies: 4, borrowed: 312, source: "Library catalogue export", year: 2025 },
  { title: "A Grammar of Rain", author: "Tomas Ibarra", published: 2019, category: "Fiction", copies: 6, borrowed: 428, source: "Library catalogue export", year: 2025 },
  { title: "How Gardens Remember", author: "June Park", published: 2023, category: "Nature", copies: 3, borrowed: 187, source: "Library catalogue export", year: 2025 },
  { title: "The Lighthouse Keeper's Ledger", author: "Ade Okafor", published: 2020, category: "Fiction", copies: 5, borrowed: 265, source: "Library catalogue export", year: 2025 },
  { title: "Baking with Stone Fruit", author: "Rosa Delgado", published: 2022, category: "Cooking", copies: 4, borrowed: 341, source: "Library catalogue export", year: 2025 },
  { title: "Small Engines, Big Ideas", author: "Priya Nair", published: 2018, category: "Technology", copies: 2, borrowed: 156, source: "Library catalogue export", year: 2025 },
  { title: "The Winter Beekeeper", author: "Lars Hendricks", published: 2024, category: "Nature", copies: 3, borrowed: 203, source: "Library catalogue export", year: 2025 },
  { title: "Maps for Lost Walkers", author: "Ines Duarte", published: 2021, category: "Travel", copies: 5, borrowed: 289, source: "Library catalogue export", year: 2025 },
];

// Checkouts per month, 2025 (adds up to LIBRARY_KPI.checkouts2025).
const MONTHLY_CHECKOUTS_2025 = [
  { month: "Jan", checkouts: 312 },
  { month: "Feb", checkouts: 298 },
  { month: "Mar", checkouts: 345 },
  { month: "Apr", checkouts: 331 },
  { month: "May", checkouts: 362 },
  { month: "Jun", checkouts: 389 },
  { month: "Jul", checkouts: 421 },
  { month: "Aug", checkouts: 415 },
  { month: "Sep", checkouts: 378 },
  { month: "Oct", checkouts: 402 },
  { month: "Nov", checkouts: 395 },
  { month: "Dec", checkouts: 432 },
];

// Opening hours (static, but keep them in data so every page agrees).
const OPENING_HOURS = [
  { days: "Monday – Friday", hours: "9:00 – 19:00" },
  { days: "Saturday", hours: "9:00 – 17:00" },
  { days: "Sunday", hours: "Closed" },
];
