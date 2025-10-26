import os
import requests

import json

with open('imagesArray.json', 'r') as file:
    imagesArray = json.load(file)

from dotenv import load_dotenv

load_dotenv()

unsplash_access_key = os.getenv("UNSPLASH_ACCESS_KEY")

directory_path = "languages"

# Ensure the directory exists (optional, but good practice)
os.makedirs(directory_path, exist_ok=True)

def download_image_requests(image_url, save_path):
    try:
        response = requests.get(image_url, stream=True)
        response.raise_for_status()  # Raise an exception for bad status codes

        with open(save_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)
        print(f"Image downloaded successfully to {save_path}")
    except requests.exceptions.RequestException as e:
        print(f"Error downloading image: {e}")

for image in imagesArray:
    image_url = image['urls']['regular']
    save_path = f"{directory_path}/{image['id']}.jpeg"
    download_image_requests(image_url, save_path)