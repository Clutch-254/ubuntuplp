import requests
import os
from urllib.parse import urlparse

def create_directory():
    directory = "Fetched_Images"
    if not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)
        print(f"Created directory: {directory}")
    else:
        print(f"Directory '{directory}' already exists")
    return directory

def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    if not filename or '.' not in filename:
        filename = "downloaded_image.jpg"
    
    return filename

def download_image(url, directory):
    try:
        print(f"Attempting to download image from: {url}")
        
        response = requests.get(url, timeout=10)
        
        response.raise_for_status()
        
        content_type = response.headers.get('content-type', '')
        if 'image' not in content_type:
            print(f"Warning: The URL might not point to an image. Content-Type: {content_type}")
            proceed = input("Do you want to proceed anyway? (yes/no): ").lower()
            if proceed != 'yes':
                print("Download cancelled.")
                return
        
        filename = get_filename_from_url(url)
        filepath = os.path.join(directory, filename)
        
        counter = 1
        base_filename, extension = os.path.splitext(filename)
        while os.path.exists(filepath):
            filename = f"{base_filename}_{counter}{extension}"
            filepath = os.path.join(directory, filename)
            counter += 1
        
        with open(filepath, 'wb') as file:
            file.write(response.content)
        
        print(f"Success! Image saved as: {filepath}")
        print(f"File size: {len(response.content)} bytes")
        
    except requests.exceptions.MissingSchema:
        print("Error: Invalid URL format. Please include http:// or https://")
    
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the server. Check your internet connection.")
    
    except requests.exceptions.Timeout:
        print("Error: The request timed out. The server took too long to respond.")
    
    except requests.exceptions.HTTPError as e:
        print(f"Error: HTTP error occurred: {e}")
        print(f"Status code: {response.status_code}")
    
    except requests.exceptions.RequestException as e:
        print(f"Error: An error occurred while downloading the image: {e}")
    
    except IOError as e:
        print(f"Error: Could not save the image to disk: {e}")
    
    except Exception as e:
        print(f"Unexpected error: {e}")

def main():
    print("=== Image Downloader ===")
    print("Ubuntu Principles: Community, Respect, Sharing, Practicality\n")
    
    directory = create_directory()
    
    url = input("\nEnter the URL of the image you want to download: ").strip()
    
    if not url:
        print("Error: No URL provided.")
        return
    
    download_image(url, directory)
    
    another = input("\nDo you want to download another image? (yes/no): ").lower()
    if another == 'yes':
        main()
    else:
        print("\nThank you for using the Image Downloader!")

main()