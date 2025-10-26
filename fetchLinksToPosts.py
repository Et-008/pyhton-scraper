from scripts.fetch import fetch_and_write_data

import os

directory_path = "posts"

# Ensure the directory exists (optional, but good practice)
os.makedirs(directory_path, exist_ok=True)

n = 45  # The number of times to call the function

for i in range(2, n + 1):
    # Example usage:
    target_url = f"https://lokalise.com/blog/page/{i}"  # Replace with your desired URL
    filename = f"page_{i}.html"
    output_filename = os.path.join(directory_path, filename)  # Replace with your desired filename
    fetch_and_write_data(target_url, output_filename)
