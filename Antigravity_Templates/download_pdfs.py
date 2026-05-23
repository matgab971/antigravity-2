import re
import os
import subprocess

md_file = r"C:\Users\User\.gemini\antigravity\brain\149ae1db-e6af-48a8-ab58-52b11ecb5f9e\.system_generated\steps\5\content.md"
dest_dir = r"C:\Users\User\AppData\Local\CapCut\Videos\react\qualité de l'eau"

if not os.path.exists(dest_dir):
    os.makedirs(dest_dir)

with open(md_file, 'r', encoding='utf-8') as f:
    content = f.read()

links = re.findall(r'\[(.*?)\]\((https://www.guadeloupe.ars.sante.fr/media/[^)]+)\)', content)

print(f"Found {len(links)} media links.")

downloaded = set()

for text, url in links:
    if url in downloaded:
        continue
    downloaded.add(url)
    
    filename = text.replace(' (pdf', '').replace('\xa0', '').strip()
    filename = re.sub(r'\(pdf,.*?\)', '', filename, flags=re.IGNORECASE).strip()
    filename = re.sub(r'[\\/*?:"<>|]', "_", filename)
    
    if not filename.lower().endswith('.pdf'):
        filename += '.pdf'
        
    file_path = os.path.join(dest_dir, filename)
    print(f"Downloading: {filename} from {url}")
    
    try:
        cmd = [
            'curl.exe',
            '-A', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            '-H', 'Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            '-H', 'Accept-Language: en-US,en;q=0.9,fr;q=0.8',
            '-H', 'Connection: keep-alive',
            '-H', 'Sec-Fetch-Dest: document',
            '-H', 'Sec-Fetch-Mode: navigate',
            '-H', 'Sec-Fetch-Site: none',
            '-H', 'Sec-Fetch-User: ?1',
            '-H', 'Upgrade-Insecure-Requests: 1',
            '-L',  # Follow redirects
            url,
            '-o', file_path,
            '-s'  # silent
        ]
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error downloading {filename}: {e}")

print("Download complete.")
