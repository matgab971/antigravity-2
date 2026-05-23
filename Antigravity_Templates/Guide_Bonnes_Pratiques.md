# Guide des Bonnes Pratiques avec Antigravity

Ce document résume comment interagir efficacement avec moi (Antigravity) pour tes projets de développement et de création de contenu.

## 1. Organisation de tes Projets
Je te conseille de regrouper tous tes projets dans un seul dossier principal pour t'y retrouver facilement. 
Par exemple : `C:\Users\User\Documents\Projets_Dev`

Pour chaque nouveau projet, crée la structure suivante :
- `src/` : Ton code source.
- `public/` ou `assets/` : Tes images, vidéos, etc.
- `docs/` : La documentation (dont ton PRD).

## 2. Rédiger de bons prompts
- **Sois précis :** Au lieu de "Fais une app de sport", dis "Crée une PWA en React/Vite pour suivre mes séances de musculation (tractions) et de course".
- **Donne du contexte :** N'hésite pas à me rappeler que tu es Mathéo, ingénieur, et que l'esthétique compte beaucoup.
- **Valide les plans :** Quand je te propose un fichier `implementation_plan.md`, lis-le et dis-moi si cela te convient avant que je commence à coder.

## 3. Utilisation des MCP (Google Docs, NotebookLM)
- Fournis-moi toujours l'ID du Google Doc ou le lien.
- Si je te dis qu'il y a un problème de connexion, il faudra souvent relancer l'authentification via le terminal (ex: `notebooklm-mcp-auth`).
- Pense à utiliser NotebookLM pour synthétiser tes idées (comme les règles de "Bwa lévé") et demande-moi ensuite d'interroger ton Notebook pour coder la logique.
