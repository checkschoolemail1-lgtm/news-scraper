# News Scraper

Web scraper for extracting headlines and articles from news websites with export to CSV/JSON.

## Features

- Scrapes top 10 headlines from Hacker News
- Extracts titles and URLs
- Displays formatted output in terminal
- Export to CSV or JSON format
- Color-coded terminal display
- Timestamp tracking

## Installation
```bash
pip3 install beautifulsoup4 --break-system-packages
pip3 install requests --break-system-packages
```

## Usage
```bash
python3 news_scraper.py
```

Choose export format when prompted:
- `csv` - Export to CSV file
- `json` - Export to JSON file
- `both` - Export to both formats
- `n` - Don't save

## Sample Output
```
================================================================================
                    NEWS HEADLINES
================================================================================
Scraped: 2026-03-19 16:45:30
Total articles: 10

[1] Show HN: I built a neural network from scratch
    https://news.ycombinator.com/item?id=12345678
    Source: Hacker News

[2] Ask HN: What are you working on?
    https://news.ycombinator.com/item?id=87654321
    Source: Hacker News
```

## Export Formats

### CSV
```
Timestamp,Rank,Title,URL,Source
2026-03-19 16:45:30,1,Show HN: I built...,https://...,Hacker News
```

### JSON
```json
{
  "timestamp": "2026-03-19 16:45:30",
  "articles": [
    {
      "rank": 1,
      "title": "Show HN: I built a neural network from scratch",
      "url": "https://news.ycombinator.com/item?id=12345678",
      "source": "Hacker News"
    }
  ]
}
```

## Requirements

- Python 3.6+
- beautifulsoup4
- requests

## Technical Details

- Uses BeautifulSoup for HTML parsing
- Scrapes Hacker News front page
- Extracts data from titleline spans
- Handles relative and absolute URLs
- UTF-8 encoding support

## Day 19 of 90-Day Cloud Security Engineer Journey

Week 3 - Web Scraping & Data Extraction

Skills: BeautifulSoup, HTML parsing, web requests, data export

## License

Free to use for educational purposes.
