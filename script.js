/**
 * Netflix Movie Trends Dashboard — script.js
 * Responsibilities:
 *  1. Fetch insights JSON and populate KPI pills
 *  2. Animate chart cards on scroll (IntersectionObserver)
 */

// ── 1. Load insights and hydrate KPI strip ─────────────────────────────────
async function loadInsights() {
  try {
    const res = await fetch("images/insights.json");
    if (!res.ok) return; // graceful fallback — HTML defaults already set

    const data = await res.json();

    // Header stats
    setText("stat-total",  data.total_movies.toLocaleString());
    setText("stat-years",  `${data.year_range[0]} – ${data.year_range[1]}`);

    // KPI pills
    setText("kpi-genre",   formatGenre(data.top_genre));
    setText("kpi-year",    `${data.peak_year} (${data.peak_year_count.toLocaleString()})`);
    setText("kpi-rating",  data.top_rating);
    setText("kpi-longest", `${data.longest_min} min`);

  } catch (err) {
    // Dataset not present — dashboard still renders from hard-coded HTML
    console.info("insights.json not found; using static defaults.");
  }
}

/** Trim long genre names for display */
function formatGenre(genre) {
  return genre.replace("International Movies", "International")
              .replace("Movies", "")
              .trim();
}

/** Safe text setter */
function setText(id, text) {
  const el = document.getElementById(id);
  if (el) el.textContent = text;
}

// ── 2. Scroll-triggered card animations ───────────────────────────────────
function initAnimations() {
  const cards = document.querySelectorAll(".chart-card");

  // Use IntersectionObserver for efficient scroll detection
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target); // animate once
        }
      });
    },
    {
      threshold: 0.08,  // trigger when 8% of card is visible
      rootMargin: "0px 0px -40px 0px",
    }
  );

  cards.forEach((card) => observer.observe(card));
}

// ── 3. Image lazy-load error handling ─────────────────────────────────────
function initImageErrors() {
  document.querySelectorAll(".chart-wrap img").forEach((img) => {
    img.addEventListener("error", () => {
      // Replace broken image with a placeholder message
      const wrap = img.parentElement;
      img.remove();
      const msg = document.createElement("div");
      msg.style.cssText =
        "color:#666;font-size:13px;text-align:center;padding:40px 20px;font-family:var(--font-mono)";
      msg.textContent = "Run analysis.py to generate this chart.";
      wrap.appendChild(msg);
    });
  });
}

// ── Boot ───────────────────────────────────────────────────────────────────
document.addEventListener("DOMContentLoaded", () => {
  loadInsights();
  initAnimations();
  initImageErrors();
});
