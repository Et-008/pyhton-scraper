# Python Web Scraper Project

This project is a simple Python-based web scraping tool designed to fetch and store HTML pages from a blog. It automates downloading multiple web pages and saving them locally for further processing.

## Features

- Downloads multiple HTML pages from a specified blog.
- Saves the pages in a local directory of your choice.
- Exception handling for network and file errors.
- Modular code for easier reuse and extension.

## Project Structure

```
.
├── fetchLinksToPosts.py
├── scripts/
│   └── fetch.py
├── posts/
│   └── (downloaded HTML files)
├── .gitignore
└── Readme.md
```

## How It Works

- `scripts/fetch.py` contains the `fetch_and_write_data` function, which fetches data from a URL and writes it into a specified file.
- `fetchLinksToPosts.py` uses this function to download multiple blog pages and store them in the `posts/` directory.

## Usage

1. **Install Requirements**

   Make sure you have the required packages installed.  
   This project requires `requests`:

   ```bash
   pip install requests
   ```

2. **Run the Scraper**

   Execute the main script to start fetching pages:

   ```bash
   python fetchLinksToPosts.py
   ```

   This will download a set of HTML files into the `posts/` directory.

3. **Adjust Configuration**

   - To change the number of pages or the target URLs, update the `n` variable and URL template in `fetchLinksToPosts.py`.

## Customization

- You can modify the URL structure in `fetchLinksToPosts.py` to match the site you want to scrape.
- For more complex scraping needs (extracting content, parsing data, etc.), consider using [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/bs4/doc/) or [lxml].

## Notes

- Always respect a website’s robots.txt and Terms of Service before scraping.
- Make sure you have permission to download and store data from the target website.
- Use reasonable rates for data fetching to avoid overloading servers.

## License

This project is licensed under the MIT License.

## Author

Arun Elanthamil
