import urllib.request
import re

url = 'https://www.guadeloupe.ars.sante.fr/la-qualite-de-leau-du-robinet'

req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')

# Use regex to extract all hrefs and their anchor text
links = re.findall(r'<a[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', html, re.IGNORECASE | re.DOTALL)

for href, text in links:
    # remove HTML tags from text
    clean_text = re.sub(r'<[^>]+>', '', text).strip()
    if clean_text and ('#main-' not in href):
        print(f"HREF: {href}\nTEXT: {clean_text}\n---")
