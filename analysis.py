"""
Netflix Movie Trends Dashboard - Data Analysis Script
Author: Portfolio Project
Description: Cleans the Netflix dataset and generates all chart images used in the dashboard.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

# ── Configuration ──────────────────────────────────────────────────────────────
DATA_PATH   = "data/netflix_titles.csv"
OUTPUT_DIR  = "images"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Palette — muted, modern, recruiter-friendly
PALETTE     = ["#E50914", "#B81D24", "#F5A623", "#D0D0D0", "#A8A8A8",
               "#7A7A7A", "#4A4A4A", "#C0392B", "#E74C3C", "#EC7063"]
ACCENT      = "#E50914"   # Netflix red
BG          = "#141414"   # near-black
FG          = "#FFFFFF"
CARD        = "#1C1C1C"

plt.rcParams.update({
    "figure.facecolor":  BG,
    "axes.facecolor":    CARD,
    "axes.edgecolor":    "#333333",
    "axes.labelcolor":   FG,
    "xtick.color":       "#AAAAAA",
    "ytick.color":       "#AAAAAA",
    "text.color":        FG,
    "grid.color":        "#2A2A2A",
    "grid.linestyle":    "--",
    "font.family":       "DejaVu Sans",
    "axes.spines.top":   False,
    "axes.spines.right": False,
})

# ── 1. Load & Clean ────────────────────────────────────────────────────────────
df = pd.read_csv(DATA_PATH)

# Keep only Movies
movies = df[df["type"] == "Movie"].copy()

# Drop rows with missing key fields
movies.dropna(subset=["release_year", "rating", "listed_in"], inplace=True)

# Parse duration to minutes (integer)
movies["duration_min"] = (
    movies["duration"]
    .str.replace(" min", "", regex=False)
    .pipe(pd.to_numeric, errors="coerce")
)
movies.dropna(subset=["duration_min"], inplace=True)

# Clean release_year to integer
movies["release_year"] = movies["release_year"].astype(int)

# Explode genres (each movie may have multiple, comma-separated)
movies["genres"] = movies["listed_in"].str.split(", ")
movies_exploded = movies.explode("genres")

print(f"✅ Loaded {len(movies):,} movies after cleaning.")
print(f"   Year range: {movies['release_year'].min()} – {movies['release_year'].max()}")
print(f"   Unique ratings: {sorted(movies['rating'].unique())}")

# ── 2. Chart helpers ───────────────────────────────────────────────────────────

def save(fig, name):
    path = os.path.join(OUTPUT_DIR, name)
    fig.savefig(path, dpi=150, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
    print(f"   Saved → {path}")

# ── Chart 1: Movies Released Per Year ─────────────────────────────────────────
print("\n📊 Chart 1: Movies per year …")
per_year = (
    movies[movies["release_year"] >= 1990]
    .groupby("release_year")
    .size()
    .reset_index(name="count")
)

fig, ax = plt.subplots(figsize=(11, 4.5))
ax.plot(per_year["release_year"], per_year["count"],
        color=ACCENT, linewidth=2.5, marker="o", markersize=4)
ax.fill_between(per_year["release_year"], per_year["count"],
                alpha=0.15, color=ACCENT)
ax.set_title("Movies Released Per Year", fontsize=15, fontweight="bold", pad=14)
ax.set_xlabel("Release Year", fontsize=11)
ax.set_ylabel("Number of Movies", fontsize=11)
ax.yaxis.grid(True)
ax.set_xlim(per_year["release_year"].min(), per_year["release_year"].max())
save(fig, "chart1_movies_per_year.png")

# ── Chart 2: Top 15 Most Common Genres ────────────────────────────────────────
print("📊 Chart 2: Most common genres …")
genre_counts = (
    movies_exploded["genres"]
    .value_counts()
    .head(15)
    .sort_values()   # ascending so longest bar is at top
)

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(genre_counts.index, genre_counts.values,
               color=PALETTE[:len(genre_counts)], edgecolor="none", height=0.65)
# Value labels
for bar in bars:
    ax.text(bar.get_width() + 8, bar.get_y() + bar.get_height() / 2,
            f"{int(bar.get_width()):,}", va="center", fontsize=9, color="#CCCCCC")
ax.set_title("Most Common Movie Genres", fontsize=15, fontweight="bold", pad=14)
ax.set_xlabel("Number of Movies", fontsize=11)
ax.xaxis.grid(True)
save(fig, "chart2_top_genres.png")

# ── Chart 3: Ratings Distribution ─────────────────────────────────────────────
print("📊 Chart 3: Ratings distribution …")
# Keep only the most meaningful ratings
valid_ratings = ["G", "PG", "PG-13", "R", "NC-17", "TV-Y", "TV-Y7",
                 "TV-G", "TV-PG", "TV-14", "TV-MA", "NR", "UR"]
rating_counts = (
    movies[movies["rating"].isin(valid_ratings)]
    ["rating"]
    .value_counts()
    .reindex(valid_ratings)
    .dropna()
)

fig, ax = plt.subplots(figsize=(10, 4.5))
bars = ax.bar(rating_counts.index, rating_counts.values,
              color=ACCENT, edgecolor="none", width=0.6, alpha=0.88)
for bar in bars:
    if bar.get_height() > 0:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 5,
                f"{int(bar.get_height()):,}", ha="center", fontsize=8, color="#CCCCCC")
ax.set_title("Content Rating Distribution", fontsize=15, fontweight="bold", pad=14)
ax.set_xlabel("Rating", fontsize=11)
ax.set_ylabel("Number of Movies", fontsize=11)
ax.yaxis.grid(True)
save(fig, "chart3_ratings_distribution.png")

# ── Chart 4: Top 10 Longest Movies (proxy for "top-rated" — no ratings col) ──
# Note: The dataset has no numeric rating score. We use duration as a notable metric.
# Top 10 by duration reveals interesting long-form content.
print("📊 Chart 4: Top 10 longest movies …")
top10 = (
    movies[["title", "duration_min", "release_year"]]
    .sort_values("duration_min", ascending=False)
    .head(10)
    .sort_values("duration_min")   # ascending for horizontal bar
)

fig, ax = plt.subplots(figsize=(10, 5.5))
bars = ax.barh(top10["title"], top10["duration_min"],
               color=PALETTE[:10], edgecolor="none", height=0.6)
for bar in bars:
    ax.text(bar.get_width() + 4, bar.get_y() + bar.get_height() / 2,
            f"{int(bar.get_width())} min", va="center", fontsize=9, color="#CCCCCC")
ax.set_title("Top 10 Longest Movies on Netflix", fontsize=15, fontweight="bold", pad=14)
ax.set_xlabel("Duration (minutes)", fontsize=11)
ax.xaxis.grid(True)
save(fig, "chart4_top10_longest.png")

# ── Chart 5: Average Duration Per Genre (top 12) ──────────────────────────────
print("📊 Chart 5: Average duration per genre …")
avg_duration = (
    movies_exploded.groupby("genres")["duration_min"]
    .mean()
    .sort_values(ascending=False)
    .head(12)
    .round(1)
    .sort_values()   # ascending for horizontal bar
)

fig, ax = plt.subplots(figsize=(10, 5.5))
bars = ax.barh(avg_duration.index, avg_duration.values,
               color=PALETTE[:len(avg_duration)], edgecolor="none", height=0.65)
for bar in bars:
    ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height() / 2,
            f"{bar.get_width():.0f} min", va="center", fontsize=9, color="#CCCCCC")
ax.set_title("Average Movie Duration by Genre", fontsize=15, fontweight="bold", pad=14)
ax.set_xlabel("Average Duration (minutes)", fontsize=11)
ax.xaxis.grid(True)
save(fig, "chart5_avg_duration_genre.png")

# ── Export key insights as JSON for the frontend ──────────────────────────────
import json

insights = {
    "total_movies":    int(len(movies)),
    "year_range":      [int(movies["release_year"].min()), int(movies["release_year"].max())],
    "top_genre":       str(movies_exploded["genres"].value_counts().idxmax()),
    "top_rating":      str(movies["rating"].value_counts().idxmax()),
    "peak_year":       int(per_year.loc[per_year["count"].idxmax(), "release_year"]),
    "peak_year_count": int(per_year["count"].max()),
    "longest_movie":   str(top10.iloc[-1]["title"]),
    "longest_min":     int(top10.iloc[-1]["duration_min"]),
}

with open("images/insights.json", "w") as f:
    json.dump(insights, f, indent=2)

print("\n✅ All charts saved. Insights exported to images/insights.json")
print(json.dumps(insights, indent=2))
