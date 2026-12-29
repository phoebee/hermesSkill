#!/usr/bin/env python3
"""
Image downloader template for gathering training data.
Usage: python image_downloader.py --urls urls.txt --output ./output
"""

import requests
import os
import argparse
from urllib.parse import urlparse
import time

def download_images(urls, output_dir, max_retries=3, delay=1):
    """
    Download images from URLs.
    
    Args:
        urls: List of image URLs
        output_dir: Directory to save images
        max_retries: Max retry attempts per URL
        delay: Delay between requests in seconds
    """
    os.makedirs(output_dir, exist_ok=True)
    
    for i, url in enumerate(urls):
        print(f"[{i+1}/{len(urls)}] Processing: {url}")
        
        for attempt in range(max_retries):
            try:
                # Parse filename from URL
                parsed = urlparse(url)
                filename = os.path.basename(parsed.path)
                if not filename:
                    # Fallback to URL hash
                    import hashlib
                    filename = f"img_{hashlib.sha256(url.encode()).hexdigest()[:16]}.jpg"
                
                # Clean filename
                filename = os.path.splitext(filename)[0] + ".jpg"
                
                response = requests.get(url, stream=True, timeout=15)
                response.raise_for_status()
                
                file_path = os.path.join(output_dir, filename)
                
                # Check if file already exists
                if os.path.exists(file_path):
                    print(f"  → Already exists: {filename}")
                    continue
                
                # Write file
                with open(file_path, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        if chunk:
                            f.write(chunk)
                
                print(f"  ✓ Saved: {filename}")
                
            except requests.exceptions.RequestException as e:
                print(f"  ✗ Failed (attempt {attempt+1}): {e}")
                if attempt < max_retries - 1:
                    time.sleep(delay * (attempt + 1))  # Exponential backoff
            except Exception as e:
                print(f"  ✗ Error: {e}")
                
        time.sleep(delay)  # Respectful delay between requests

def main():
    parser = argparse.ArgumentParser(description="Download images from URLs")
    parser.add_argument('--urls', type=str, help='File containing URLs (one per line)')
    parser.add_argument('--output', type=str, default='./output', 
                        help='Output directory')
    parser.add_argument('--delay', type=float, default=1, help='Delay between requests')
    
    args = parser.parse_args()
    
    if args.urls:
        with open(args.urls, 'r') as f:
            urls = [line.strip() for line in f if line.strip()]
    else:
        urls = []
        # Interactive mode
        while True:
            url = input("Enter URL (or press Enter to quit): ").strip()
            if not url:
                break
            urls.append(url)
        
        if not urls:
            print("No URLs provided.")
            return
    
    print(f"\nDownloading {len(urls)} images...\n")
    download_images(urls, args.output, delay=args.delay)
    print(f"\nDone! Images saved to: {os.path.abspath(args.output)}")

if __name__ == '__main__':
    main()