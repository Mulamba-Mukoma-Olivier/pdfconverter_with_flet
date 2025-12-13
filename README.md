
# Convertisseur de Formats de Fichiers

Une application desktop pour convertir des formats de fichiers utilisant Pandoc.

## Formats Supportés

- PDF
- DOCX
- ODT
- TXT
- HTML
- RTF
- EPUB

## Prérequis

- pandoc (installé système)
- wkhtmltopdf (pour PDF)

## Installation de dépendances système

Sur Ubuntu/Debian :
```
sudo apt install pandoc wkhtmltopdf
```

Sur macOS :
```
brew install pandoc wkhtmltopdf
```

Sur Windows :
- Téléchargez et installez pandoc : https://pandoc.org/installing.html
- Téléchargez et installez wkhtmltopdf : https://wkhtmltopdf.org/downloads.html


## Utilisation

1. Dans le dossier `dist/app/`, lancez l'application exécutable `app`
2. Cliquez sur "Sélectionner le Fichier d'Entrée"
3. Choisissez le format de sortie souhaité
4. Cliquez sur "Convertir"
5. Le fichier converti sera créé dans le même dossier que le fichier original

## Structure de l'exécutable

L'exécutable est organisé comme suit :
```
dist/app/
├── app              # Exécutable principal
└── _internal/       # Dossier contenant toutes les dépendances
    ├── base_library.zip
    ├── *.so         # Bibliothèques dynamiques
    └── ...          # Autres fichiers nécessaires
```

## Création de l'exécutable

Pour générer un nouvel exécutable :

1. Installez PyInstaller :
   ```
   pip install pyinstaller
   ```

2. Générez l'exécutable :
   ```
   pyinstaller --onedir --windowed app.py
   ```

3. L'exécutable sera créé dans le dossier `dist/app/`

## Partage

L'ensemble du dossier `dist/app/` peut être partagé tel quel sans installation Python. Les utilisateurs n'ont besoin que d'installer les dépendances système (pandoc et wkhtmltopdf) sur leur système.
