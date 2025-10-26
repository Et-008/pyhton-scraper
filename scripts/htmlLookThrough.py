from bs4 import BeautifulSoup

import json

import os

linksArray = []

folder_path = 'posts'

for filename in os.listdir(folder_path):
    full_path = os.path.join(folder_path, filename)
    if os.path.isfile(full_path):
        with open(full_path, 'r', encoding='utf-8') as file:
            html_content = file.read()

            # Create a Beautiful Soup object
            soup = BeautifulSoup(html_content, "html.parser")

            def htmlLookThrough(soup):
                for a in soup.select('a[data-test-id="blog-card-link"]'):
                    linksArray.append(a['href'])

            htmlLookThrough(soup)


with open('linksArray.json', 'w') as file:
    json.dump(linksArray, file)