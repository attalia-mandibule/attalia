import os
import sys
from datetime import date

# Chemin racine = dossier parent du script (donc Blog/)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CATEGORIES = {
    "histoire": os.path.join(ROOT, "docs", "histoire"),
    "légende": os.path.join(ROOT, "docs", "légende"),
}

def slugify(title: str) -> str:
    replacements = {
        "é": "e", "è": "e", "ê": "e", "ë": "e",
        "à": "a", "â": "a", "ä": "a",
        "ô": "o", "ö": "o", "î": "i",
        "ù": "u", "û": "u", "ç": "c",
        " ": "-", "'": "-", "/": "-",
    }
    slug = title.lower()
    for char, replacement in replacements.items():
        slug = slug.replace(char, replacement)
    return slug

def create_article(title: str, category: str) -> None:
    if category not in CATEGORIES:
        print(f"Catégorie inconnue. Choisis parmi : {list(CATEGORIES.keys())}")
        sys.exit(1)

    slug = slugify(title)
    today = date.today().strftime("%Y-%m-%d")
    folder = CATEGORIES[category]
    filepath = os.path.join(folder, f"{slug}.md")

    if os.path.exists(filepath):
        print(f"L'article existe déjà : {filepath}")
        sys.exit(1)

    content = f"""---
title: {title}
date: {today}
categories:
  - {category}
tags: []
---

# {title}

*Introduction de l'article...*

## Contexte historique

## Analyse

## Conclusion

---
*Sources et références :*
"""

    os.makedirs(folder, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Article créé : {filepath}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage : python scripts/new_article.py \"Titre de l'article\" categorie")
        print("Exemple : python scripts/new_article.py \"Le mythe de Prométhée\" legendes")
        sys.exit(1)

    create_article(title=sys.argv[1], category=sys.argv[2])