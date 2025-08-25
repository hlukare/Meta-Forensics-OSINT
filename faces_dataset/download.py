import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

def download_faculty_images(page_url, folder='faculty_images'):
    os.makedirs(folder, exist_ok=True)
    
    headers = {'User-Agent': 'Mozilla/5.0'}
    resp = requests.get(page_url, headers=headers)
    resp.raise_for_status()
    
    soup = BeautifulSoup(resp.text, 'html.parser')
    img_tags = soup.find_all('img')
    print(f"Found {len(img_tags)} images on the page.")
    
    for idx, img in enumerate(img_tags, start=1):
        src = img.get('src') or img.get('data-src')
        if not src:
            continue
        
        img_url = urljoin(page_url, src)
        try:
            img_resp = requests.get(img_url, headers=headers)
            img_resp.raise_for_status()
        except Exception as e:
            print(f"Failed to download {img_url}: {e}")
            continue
        
        name = img.get('alt')
        if not name:
            path = urlparse(img_url).path
            name = os.path.basename(path) or f'image_{idx}'
        name = name.strip().replace(' ', '_')
        
        ext = os.path.splitext(urlparse(img_url).path)[1] or '.jpg'
        filename = f"{name}{ext}"
        
        safe_path = os.path.join(folder, filename)
        with open(safe_path, 'wb') as f:
            f.write(img_resp.content)
        
        print(f"Downloaded {img_url} → {safe_path}")

if __name__ == "__main__":
    faculty_page = 'https://www.kkwagh.edu.in/engineering/academics/faculty'
    download_faculty_images(faculty_page)
