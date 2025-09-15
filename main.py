import requests
import os
import hashlib
from urllib.parse import urlparse

def fetch_image(url, fetched_hashes):
    """Fetch and save a single image from the provided URL."""
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image with a short timeout
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Raise exception for HTTP errors

        # Check content type to ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (not an image): {url}")
            return

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:  # No filename in URL, generate one
            filename = "downloaded_image.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Compute hash to avoid duplicates
        file_bytes = response.content
        file_hash = hashlib.md5(file_bytes).hexdigest()
        if file_hash in fetched_hashes:
            print(f"✗ Duplicate skipped: {filename}")
            return
        fetched_hashes.add(file_hash)

        # Save the image in binary mode
        with open(filepath, 'wb') as f:
            f.write(file_bytes)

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
    urls = input("Please enter image URL(s) (separate multiple URLs with spaces): ").split()

    # Track fetched file hashes to avoid duplicates
    fetched_hashes = set()

    for url in urls:
        fetch_image(url.strip(), fetched_hashes)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
