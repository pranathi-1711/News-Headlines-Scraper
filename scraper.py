
# NEWS HEADLINES SCRAPER
# Elevate Labs - Task 3

import requests
from bs4 import BeautifulSoup

# News website URL
url = "https://www.bbc.com/news"

# User-Agent identifies the client making the request
headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    # Send GET request
    response = requests.get(url, headers=headers, timeout=15)

    # Check whether request was successful
    response.raise_for_status()

    # Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all h2 tags
    headings = soup.find_all("h2")

    # Extract and clean headlines
    headlines = []
    for heading in headings:
        title = heading.get_text(strip=True)

        if title and title not in headlines:
            headlines.append(title)

    # Save headlines into a text file
    if headlines:
        with open("headlines.txt", "w", encoding="utf-8") as file:
            for index, headline in enumerate(headlines, start=1):
                file.write(f"{index}. {headline}\n")

        print(f"Successfully scraped {len(headlines)} headlines!")
        print("Headlines saved in headlines.txt")

    else:
        print("No headlines found. The website structure may have changed.")

except requests.exceptions.RequestException as error:
    print("Error while fetching the website:", error)

except Exception as error:
    print("An unexpected error occurred:", error)
