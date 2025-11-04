# 🎬 Top 50 Movies Web Scraper

A Python project that scrapes data of the **Top 100 Most Highly-Ranked Films** (archived from EverybodyWiki), extracts the **top 50 films**, and saves the results into both a **CSV file** and a **SQLite database**.

---

## 🧠 Project Overview

This script demonstrates a complete mini data pipeline:

1. **Web scraping** using `requests` and `BeautifulSoup`
2. **Data cleaning and structuring** using `pandas`
3. **Data storage** in two formats:
   - `top_50_films.csv`
   - SQLite database `Movies.db`

The target dataset is taken from an archived page:
> [100 Most Highly-Ranked Films (EverybodyWiki)](https://web.archive.org/web/20230902185655/https://en.everybodywiki.com/100_Most_Highly-Ranked_Films)

---

## 🧩 Repository Name

**top-50-movies-scraper**

---

## 📂 Project Structure

```
top-50-movies-scraper/
│
├── movies_scraper.py # Main Python script
├── top_50_films.csv # Output CSV file
├── Movies.db # SQLite database
└── README.md # Project documentation
```
