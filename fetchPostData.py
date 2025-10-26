from scripts.fetchAndCreateJson import fetch_and_create_json

import os

import json

with open('linksArray.json', 'r') as file:
    linksArray = json.load(file)

for index, link in enumerate(linksArray):
    authorIndex = 0 if index % 2 == 0 else 1
    fetch_and_create_json(f'https://lokalise.com{link}', f'post/blog_{index}.json', authorIndex)
