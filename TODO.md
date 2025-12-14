# 🔄 Convertisseur de Formats de Fichiers - Flet

## Description
Application moderne de conversion de fichiers entre différents formats, développée avec Flet pour une interface utilisateur élégante et responsive.

## Fonctionnalités
- 🎨 Interface moderne avec Flet
- 🔄 Conversion entre 7 formats : PDF, DOCX, ODT, TXT, HTML, RTF, EPUB
- 📁 Sélection de fichiers intuitive
- ⏳ Conversion asynchrone avec indicateur de progression
- 📊 Affichage des résultats en temps réel
- 🔍 Vérification automatique des dépendances
- 📂 Ouverture directe du dossier de destination

## Applications disponibles

### 1. 🚀 Interface Flet moderne (app_flet.py)
- Interface utilisateur moderne et responsive
- Design Material Design 3
- Support des thèmes clair/sombre
- Conversion asynchrone non-bloquante
- Notifications et feedback utilisateur

### 2. 🌐 API FastAPI (app_fastapi.py)
- API REST pour intégration web
- Interface web HTML intégrée
- Endpoints pour upload et conversion
- Documentation Swagger automatique (/docs)
- Support des conversions par lot

### 3. ⌨️ Interface CLI (app_cli.py)
- Ligne de commande pour automatisation
- Conversion par lot possible
- Scriptable et intégrable

### 4. 🖥️ Interface Tkinter (app.py)
- Interface graphique classique
- Compatibilité avec systèmes plus anciens

## Installation

### Prérequis système
- Python 3.8+
- Pandoc : https://pandoc.org/installing.html
- wkhtmltopdf (pour conversion PDF)

### Installation des dépendances Python
```bash
pip install -r requirements.txt
```

## Utilisation

### Interface Flet (Recommandée)
```bash
python app_flet.py
```

### API FastAPI
```bash
python app_fastapi.py
```
Puis ouvrir http://localhost:8000

### Interface CLI
```bash
python app_cli.py --help
```

### Interface Tkinter
```bash
python app.py
```

## Formats supportés

| Format | Extension | Lecture | Écriture |
|--------|-----------|---------|----------|
| PDF | .pdf | ❌ | ✅ |
| Microsoft Word | .docx | ✅ | ✅ |
| OpenDocument | .odt | ✅ | ✅ |
| Texte brut | .txt | ✅ | ✅ |
| HTML | .html | ✅ | ✅ |
| Rich Text Format | .rtf | ✅ | ✅ |
| EPUB | .epub | ✅ | ✅ |
| Markdown | .md | ✅ | ❌ |

## Dépendances Python
- **pypandoc** : Interface Python pour Pandoc
- **flet** : Framework d'interface moderne
- **fastapi** : Framework web moderne
- **uvicorn** : Serveur ASGI pour FastAPI
- **python-multipart** : Support des uploads de fichiers
- **aiofiles** : Operations asynchrones sur fichiers

## Status du projet
- [x] Application Flet créée et testée
- [x] API FastAPI fonctionnelle
- [x] Interface CLI améliorée
- [x] Interface Tkinter maintenue
- [x] Dépendances configurées (Docker supprimé)
- [x] Documentation mise à jour
- [ ] Tests unitaires
- [ ] Package de distribution
- [ ] Interface web standalone
