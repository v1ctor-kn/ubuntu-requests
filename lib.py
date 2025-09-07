import os
import requests
from urllib.parse import urlparse

url = input("enter url of image:").strip()
os.makedirs("Fetched_Images", exist_ok=True)
def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

try:
    response = requests.get(url)
    response.raise_for_status()  # Raises HTTPError for bad responses

    filename = get_filename_from_url(url)
    filepath = os.path.join("Fetched_Images", filename)

    with open(filepath, "wb") as f:
        f.write(response.content)

    print(f"✅ Image saved as: {filepath}")

except requests.exceptions.RequestException as e:
    print(f"⚠️ Failed to fetch image: {e}")



