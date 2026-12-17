# News Headlines Scraper

## Overview
A Python-based web scraping application that collects news headlines from the BBC News website using Requests and BeautifulSoup.

## Features
- Sends HTTP GET requests to fetch webpage content.
- Parses HTML using BeautifulSoup.
- Extracts headlines from HTML heading tags.
- Removes duplicate headlines.
- Saves extracted headlines into a text file.
- Handles request errors and unexpected exceptions.

## Technologies Used
- Python 3
- Requests
- BeautifulSoup4
- HTML Parsing
- File Handling
- Exception Handling

## How to Run

1. Install Python.
2. Install the required packages:

   ```bash
   py -m pip install requests beautifulsoup4
   ```

3. Run the application:

   ```bash
   py scraper.py
   ```

4. The extracted headlines will be saved automatically in `headlines.txt`.

## Project Structure

```text
News-Headlines-Scraper/
├── scraper.py
├── headlines.txt
└── README.md
```

## Learning Outcomes
- Understanding HTTP GET requests.
- Fetching webpage content using Requests.
- Parsing HTML with BeautifulSoup.
- Extracting information using HTML tags.
- Saving scraped data into text files.
- Handling exceptions in Python.

## Internship
Elevate Labs – Python Developer Internship

## Author
Pranathi Bhanu Velpula