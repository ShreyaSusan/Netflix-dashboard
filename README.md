# 🎬 Netflix Movie Trends Dashboard

A clean, data-driven web dashboard that explores **6,126 Netflix movies** spanning nearly 80 years of cinema. Built as a portfolio project to demonstrate Python data analysis and frontend development skills.

---

## Problem Statement

Netflix's public title catalog contains rich metadata — genres, ratings, release years, durations — but no built-in analytics view. This project transforms that raw CSV into a visual story: **When did Netflix's library explode? What does its audience actually watch? Which genres dominate?**

---

## Tools & Stack

| Layer | Tools |
|-------|-------|
| **Data Cleaning** | Python, pandas |
| **Visualisation** | matplotlib, seaborn |
| **Frontend** | HTML5, CSS3, Vanilla JS |
| **Fonts** | Google Fonts (Playfair Display, DM Sans, DM Mono) |

---

## Key Insights

1. **Content explosion post-2010** — Netflix's movie library barely existed before 2012. By 2018 it peaked at **767 new titles in a single year**, reflecting the streaming arms race.

2. **Global ambition** — *International Movies* is the single largest genre, ahead of Dramas and Comedies, showing Netflix's deliberate bet on non-English content.

3. **Adult-skewing catalog** — Over half the library carries mature ratings (TV-MA or R), signalling that Netflix primarily targets adult viewers, not family audiences.

4. **Long-form outliers** — *Black Mirror: Bandersnatch* sits at 312 minutes thanks to its interactive branching structure. Most movies cluster between 90–120 minutes.

5. **Classic & Cult movies run long** — Genre averages show Classic and Cult films have the highest average runtimes; Stand-Up Comedy specials are the shortest format.

---

## Project Structure

```
/project
├── data/
│   └── netflix_titles.csv      # Source dataset (Kaggle)
├── images/
│   ├── chart1_movies_per_year.png
│   ├── chart2_top_genres.png
│   ├── chart3_ratings_distribution.png
│   ├── chart4_top10_longest.png
│   ├── chart5_avg_duration_genre.png
│   └── insights.json           # Key stats for the frontend
├── analysis.py                 # Data cleaning + chart generation
├── index.html                  # Dashboard UI
├── style.css                   # Styling
├── script.js                   # Animations + dynamic data binding
└── README.md
```

---

## How to Run

### 1. Install Python dependencies
```bash
pip install pandas matplotlib seaborn
```

### 2. Generate charts
```bash
python analysis.py
```
This reads `data/netflix_titles.csv`, cleans it, and saves five PNG charts plus `insights.json` to the `images/` folder.

### 3. Open the dashboard
Simply open `index.html` in any modern browser.

> **Note:** If you serve the files locally (e.g. with `python -m http.server`), the `insights.json` fetch will work correctly. Opening the file directly via `file://` may block the JSON request in some browsers — chart images will still display.

---

## Dataset

- **Source:** [Netflix Movies and TV Shows — Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)
- **Rows:** 8,809 total titles (6,126 movies after filtering)
- **Fields used:** `type`, `title`, `release_year`, `rating`, `duration`, `listed_in`

---

*Portfolio project — not affiliated with Netflix, Inc.*
