import urllib.request
import re
import os
from urllib.parse import urljoin

url = 'https://www.guadeloupe.ars.sante.fr/la-qualite-de-leau-du-robinet'
dest_dir = r"C:\Users\User\AppData\Local\CapCut\Videos\react\qualité de l'eau"

if not os.path.exists(dest_dir):
    os.makedirs(dest_dir)

req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')

# Find all hrefs
links = re.findall(r'href=["\'](.*?)["\']', html)

# Filter for documents (like .pdf or /system/files/)
doc_links = []
for link in links:
    if '/system/files/' in link or '.pdf' in link.lower() or '/document/' in link:
        full_url = urljoin(url, link)
        if full_url not in doc_links:
            doc_links.append(full_url)

print(f"Found {len(doc_links)} documents.")

for i, doc_url in enumerate(doc_links):
    try:
        # Extract filename from URL
        filename = doc_url.split('/')[-1]
        if '?' in filename:
            filename = filename.split('?')[0]
        
        # fallback if filename is empty or not obvious
        if not filename or filename.endswith('.fr') or filename.endswith('.com'):
            filename = f"document_{i}.pdf"
            
        # URL decode filename
        import urllib.parse
        filename = urllib.parse.unquote(filename)
            
        file_path = os.path.join(dest_dir, filename)
        
        print(f"Downloading {doc_url} to {filename}...")
        req = urllib.request.Request(doc_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response, open(file_path, 'wb') as out_file:
            out_file.write(response.read())
            
    except Exception as e:
        print(f"Failed to download {doc_url}: {e}")

print("Done.")
