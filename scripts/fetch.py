import requests

def fetch_and_write_data(url, filename):
    """
    Fetches data from a given URL and writes it to a local file.

    Args:
        url (str): The URL from which to fetch data.
        filename (str): The name of the file to create and write data into.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"Data successfully fetched from '{url}' and written to '{filename}'.")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from URL: {e}")
    except IOError as e:
        print(f"Error writing data to file: {e}")
