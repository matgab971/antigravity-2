import re
from collections import defaultdict
import os

input_file = r"C:\Users\User\Documents\Antigravity\Antigravity_Templates\extracted_water_quality.txt"
output_file = r"C:\Users\User\Documents\Antigravity\Antigravity_Templates\water_quality_summary.md"

with open(input_file, 'r', encoding='utf-8') as f:
    content = f.read()

blocks = content.split('--- SOURCE FILE:')

commune_data = defaultdict(list)

for block in blocks[1:]:
    lines = block.strip().split('\n')
    filename = lines[0].strip(' -')
    
    if "Responsabilit" in filename or "Recommandations" in filename:
        continue # Skip general documents
        
    # Extract communes
    communes = []
    communes_match = re.search(r'personnes sur\s*\d+\s*communes?\s*\((.*?)\)', block, re.IGNORECASE)
    if communes_match:
        communes = [c.strip() for c in communes_match.group(1).split(',')]
    else:
        # Fallback to zone name from filename if commune regex fails
        zone_match = re.search(r'Zone de distribution _ (.*?)\.pdf', filename)
        if zone_match:
             communes = [zone_match.group(1).split('_')[0].strip()]
        else:
             communes = ["Inconnue"]
            
    # Extract conclusion
    conclusion = "Non précisée"
    concl_match = re.search(r'qualité202\d(.*?)Indicateur', block, re.DOTALL | re.IGNORECASE)
    if concl_match:
        conclusion = concl_match.group(1).strip().replace('\n', ' ')
        conclusion = re.sub(r'\s+', ' ', conclusion) # normalize spaces
        
    # Extract Chlordecone / Pesticides
    pesticides = "Conforme"
    if 'chlordécone' in block.lower():
        pesticides = "Présence de chlordécone signalée / Restriction possible"
    
    # Extract Bacteriology
    bacterio = "Conforme"
    if 'BACTÉRIOLOGIE' in block and 'BACTÉRIOLOGIE ATrès' not in block and 'BACTÉRIOLOGIE ABonne' not in block:
        bact_match = re.search(r'BACTÉRIOLOGIE(.*?)(?:NITRATES|PESTICIDES)', block, re.DOTALL)
        if bact_match:
             if 'Non conforme' in bact_match.group(1) or 'Dépassement' in bact_match.group(1) or 'C' in bact_match.group(1) or 'D' in bact_match.group(1):
                 bacterio = "Non conforme ou à surveiller"
                 
    info = {
        'filename': filename,
        'conclusion': conclusion,
        'pesticides': pesticides,
        'bacterio': bacterio
    }
    
    for c in communes:
        commune_data[c].append(info)

# Output formatting
with open(output_file, 'w', encoding='utf-8') as f:
    f.write("# Résumé de la Qualité de l'Eau par Commune en Guadeloupe (2024)\n\n")
    f.write("Ce résumé a été généré automatiquement à partir des fiches de synthèse de l'ARS Guadeloupe.\n\n")
    
    for commune in sorted(commune_data.keys()):
        f.write(f"## {commune}\n\n")
        for data in commune_data[commune]:
            zone_name = data['filename'].replace('Zone de distribution _ ', '').replace('.pdf', '')
            f.write(f"### Zone : {zone_name}\n")
            f.write(f"- **Conclusion Sanitaire :** {data['conclusion']}\n")
            
            if data['pesticides'] != "Conforme":
                f.write(f"- **Pesticides :** ⚠️ {data['pesticides']}\n")
            else:
                 f.write(f"- **Pesticides :** ✅ Conforme\n")
                 
            if data['bacterio'] != "Conforme":
                f.write(f"- **Bactériologie :** ⚠️ {data['bacterio']}\n")
            else:
                 f.write(f"- **Bactériologie :** ✅ Conforme\n")
            f.write("\n")
        f.write("---\n\n")

print(f"Summary written to {output_file}")
