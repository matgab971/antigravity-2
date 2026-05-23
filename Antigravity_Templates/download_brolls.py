import subprocess
import os

assets_dir = r"C:\Users\User\AppData\Local\CapCut\Videos\react\eau microplastique\assets"
os.makedirs(assets_dir, exist_ok=True)

queries = {
    "couple_infertilite": "royalty free stock footage couple sad thoughtful short",
    "ocean_pollution": "royalty free stock footage plastic beach ocean pollution",
    "eau_robinet": "royalty free stock footage pouring tap water glass short",
    "bananeraie": "royalty free stock footage banana plantation aerial",
    "scientifique_labo": "royalty free stock footage scientist water sample lab",
    "macro_microplastiques": "royalty free stock footage microplastics in water macro"
}

for name, query in queries.items():
    print(f"Downloading {name}...")
    output_template = os.path.join(assets_dir, f"{name}.%(ext)s")
    
    # We use ytsearch1 to get the first result.
    # We use match-filter to avoid long videos (we just want a B-roll, ideally under 2 minutes).
    cmd = [
        "yt-dlp",
        "--match-filter", "duration < 120",
        "--format", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
        "--output", output_template,
        f"ytsearch1:{query}"
    ]
    
    try:
        subprocess.run(cmd, check=True)
        print(f"Success for {name}.")
    except subprocess.CalledProcessError as e:
        print(f"Error downloading {name}: {e}")

print("All downloads finished.")
