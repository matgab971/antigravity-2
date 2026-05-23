import os
import PyPDF2

pdf_dir = r"C:\Users\User\AppData\Local\CapCut\Videos\react\qualité de l'eau"
output_file = r"C:\Users\User\Documents\Antigravity\Antigravity_Templates\extracted_water_quality.txt"

with open(output_file, 'w', encoding='utf-8') as outfile:
    for filename in os.listdir(pdf_dir):
        if filename.endswith(".pdf"):
            filepath = os.path.join(pdf_dir, filename)
            try:
                with open(filepath, 'rb') as f:
                    reader = PyPDF2.PdfReader(f)
                    outfile.write(f"\n--- SOURCE FILE: {filename} ---\n")
                    for page in reader.pages:
                        text = page.extract_text()
                        if text:
                            outfile.write(text + "\n")
            except Exception as e:
                outfile.write(f"\n--- FAILED TO EXTRACT: {filename} ({e}) ---\n")
                print(f"Error reading {filename}: {e}")

print("Extraction complete.")
