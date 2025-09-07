import requests
import os
import hashlib
from urllib.parse import urlparse

def get_filename_from_url(url):
    """Extract filename from URL or generate one if missing."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

def is_duplicate(file_path, content):
    """Check if the file with the same content already exists (using hash)."""
    if not os.path.exists(file_path):
        return False
    with open(file_path, "rb") as f:
        existing_hash = hashlib.md5(f.read()).hexdigest()
    new_hash = hashlib.md5(content).hexdigest()
    return existing_hash == new_hash

def fetch_image(url, folder="Fetched_Images"):
    """Fetch and save a single image from the provided URL."""
    try:
        # Create directory if it doesn't exist
        os.makedirs(folder, exist_ok=True)

        # Fetch image
        response = requests.get(url, timeout=10, headers={"User-Agent": "UbuntuFetcher/1.0"})
        response.raise_for_status()  # raise error for 4xx/5xx responses

        # Check Content-Type header (only allow images)
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (not an image): {url}")
            return

        # Determine filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(folder, filename)

        # Prevent duplicates
        if os.path.exists(filepath) and is_duplicate(filepath, response.content):
            print(f"✗ Duplicate skipped: {filename}")
            return

        # Save the image
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get multiple URLs from user
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
