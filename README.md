# Python Web Scraping Project

## Project Overview
This project is a Python-based web scraper that collects book information from [Books to Scrape](https://books.toscrape.com/). It automatically navigates through multiple pages, extracts structured information and saves the collected data in CSV and JSON formats.

## Objectives
- Automate web data collection.
- Extract structured information from paginated websites.
- Handle multiple pages efficiently.
- Store extracted information in reusable formats.

## Technologies Used
- Python 3
- Requests
- BeautifulSoup
- Pandas
- CSV and JSON

## Features
- Scrapes multiple pages automatically.
- Extracts book titles, prices, availability and ratings.
- Collects product URLs.
- Handles HTTP requests and exceptions.
- Exports data into CSV and JSON files.

## Dataset
Successfully collected 1,000 book records.

**Extracted fields:**
- Title
- Price
- Availability
- Rating
- Product URL

## Project Structure
```text
Python-Web-Scraping-Project/
│
├── scraper.py
├── books.csv
├── books.json
├── jobs.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Execution

1. Clone the repository:

```bash
git clone https://github.com/Bhavana-122/Python-Web-Scraping-Project.git
```

2. Navigate to the project folder:

```bash
cd Python-Web-Scraping-Project
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the scraper:

```bash
python scraper.py
```

## Output
The scraper generates:
- `books.csv`
- `books.json`

Both files contain the extracted book information.

## Author
Bhavana Vovaldasu

## GitHub Repository
https://github.com/Bhavana-122/Python-Web-Scraping-Project