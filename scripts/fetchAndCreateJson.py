import os
import json
import requests
from bs4 import BeautifulSoup

directory_path = "post"

# Ensure the directory exists (optional, but good practice)
os.makedirs(directory_path, exist_ok=True)

authors = [
    {"name": "Arun Elanthamil", "url": "https://lang-q.com/author/arun-elanthamil/"},
    {"name": "Mohammad Ibrahim", "url": "https://lang-q.com/author/mohammad-ibrahim/"},
]

def fetch_and_create_json(url, json_filename, authorIndex = 0):
    """
    Fetches data from a given URL and creates a JSON file.

    Args:
        url (str): The URL from which to fetch data.
        json_filename (str): The name of the JSON file to create.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        html_content = response.text
        soup = BeautifulSoup(html_content, "html.parser")
        print(f"soup: {soup.title.string}")
        # raw_json_data_to_be_created = {
        #         "url": url,
        #         "title": soup.title.string,
        #         "content": soup.get_text(),
        #         "date": soup.find('time')['datetime'],
        #         "author": authors[authorIndex]
        #     }
        # print(f"raw_json_data_to_be_created: {raw_json_data_to_be_created}")

        # Example: Extracting title and main content
        title = soup.find('h1').get_text(strip=True) if soup.find('h1') else 'No Title Found'
        
        # Assuming main content is within a specific div or article tag
        content_divs = soup.find_all('div', class_='ck-content') or soup.find_all('article')
        
        paragraphs = []

        if content_divs:
            for content_div in content_divs:
                for p_tag in content_div.find_all('p'):
                    paragraphs.append(p_tag.get_text(strip=True))

        author = soup.find(attrs={"data-test-id": "blog-header-author"})

        print(f"author: {author}")
        
        if author:
            date = author.find_next('span').find_next('span').get_text(strip=True)
            read_time = author.find(attrs={"data-test-id": "blog-header-read-time"}).get_text(strip=True)
        
        blog_data = {
            "date": date,
            "read_time": read_time,
            "author": authors[authorIndex],
            "title": title,
            "content": paragraphs,
        }

        with open(f'{directory_path}/{title}.json', 'w') as f:
            json.dump(blog_data, f, indent=4)
            print(f"Data successfully fetched from '{url}' and created JSON file '{title}'.")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from URL '{url}': {e}")
    except IOError as e:
        print(f"Error creating JSON file '{json_filename}': {e}")
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON from URL '{url}': {e}")
