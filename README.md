# Convertisseur de Formats de Fichiers

Une application Tkinter simple pour convertir des formats de fichiers utilisant Pandoc.

## Formats Supportés

- PDF
- DOCX
- ODT
- TXT
- HTML
- RTF
- EPUB

## Prérequis

- Python 3.x
- pandoc (installé système)
- pypandoc
- customtkinter
- wkhtmltopdf (pour PDF)

## Installation

1. Installez les dépendances Python :
   ```
   pip install -r requirements.txt
   ```

2. Installez pandoc (sur Ubuntu/Debian) :
   ```
   sudo apt install pandoc texlive-latex-base wkhtmltopdf
   ```

## Utilisation

Activez l'environnement virtuel :
```
source venv/bin/activate
```

Lancez l'application :
```
python app.py
```

1. Cliquez sur "Sélectionner le Fichier d'Entrée" pour choisir un fichier.
2. Choisissez le format de sortie dans le menu déroulant.
3. Cliquez sur "Convertir".

Le fichier converti sera enregistré dans le même dossier avec la nouvelle extension.

## Usage

Activate the virtual environment:
```
source venv/bin/activate
```

Run the application:
```
python app.py
```

1. Click "Select Input File" to choose a file.
2. Select the desired output format.
3. Click "Convert" to perform the conversion.

The converted file will be saved in the same directory with the new extension.