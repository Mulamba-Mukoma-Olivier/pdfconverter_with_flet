# 🔄 Convertisseur de Formats de Fichiers

Application moderne de conversion de fichiers entre différents formats, développée avec plusieurs interfaces utilisateur.

## ✨ Fonctionnalités

- 🎨 **Interface moderne** avec Flet (Material Design 3)
- 🌐 **API REST** avec FastAPI
- ⌨️ **Interface CLI** pour l'automatisation
- 🔄 **7 formats supportés** : PDF, DOCX, ODT, TXT, HTML, RTF, EPUB
- 📁 **Sélection de fichiers** intuitive
- ⏳ **Conversion asynchrone** non-bloquante
- 📊 **Feedback en temps réel**
- 🔍 **Vérification automatique** des dépendances

## 🚀 Installation rapide

```bash
# Cloner le projet
git clone <repository-url>
cd converter-pdf-to

# Installer les dépendances Python
pip install -r requirements.txt

# Installer les dépendances système (Ubuntu/Debian)
sudo apt install pandoc wkhtmltopdf
```

## 📋 Prérequis système

- **Python** 3.8+
- **Pandoc** : https://pandoc.org/installing.html
- **wkhtmltopdf** (pour les conversions PDF)

### Installation des dépendances système

**Ubuntu/Debian :**
```bash
sudo apt update
sudo apt install pandoc wkhtmltopdf
```

**macOS :**
```bash
brew install pandoc wkhtmltopdf
```

**Windows :**
Téléchargez depuis https://pandoc.org/installing.html

## 💻 Utilisation

### 🎯 Interface Flet (Recommandée)
```bash
python app_flet.py
```
Interface moderne avec design Material, conversion asynchrone et feedback visuel.

### 🌐 API FastAPI
```bash
python app_fastapi.py
```
Puis ouvrir http://localhost:8000 pour l'interface web ou http://localhost:8000/docs pour la documentation Swagger.

### ⌨️ Interface CLI
```bash
python app_cli.py --help
```
Pour l'automatisation et les scripts.

### 🖥️ Interface Tkinter
```bash
python app.py
```
Interface graphique classique (legacy).

## 📊 Formats supportés

| Format | Extension | Lecture | Écriture | Description |
|--------|-----------|---------|----------|-------------|
| **PDF** | .pdf | ❌ | ✅ | Portable Document Format |
| **Microsoft Word** | .docx | ✅ | ✅ | Format de документ Word |
| **OpenDocument** | .odt | ✅ | ✅ | Format LibreOffice/OpenOffice |
| **Texte brut** | .txt | ✅ | ✅ | Fichier texte simple |
| **HTML** | .html | ✅ | ✅ | Page web |
| **Rich Text Format** | .rtf | ✅ | ✅ | Format texte enrichi |
| **EPUB** | .epub | ✅ | ✅ | Livre électronique |
| **Markdown** | .md | ✅ | ❌ | Format de balisage léger |

## 🏗️ Architecture du projet

```
converter-pdf-to/
├── app_flet.py          # Interface Flet moderne (recommandée)
├── app_fastapi.py       # API FastAPI avec interface web
├── app_cli.py           # Interface ligne de commande
├── app.py               # Interface Tkinter (legacy)
├── requirements.txt     # Dépendances Python
├── TODO.md             # Documentation complète
└── test_*.py           # Fichiers de test
```

## 🛠️ Dépendances Python

```txt
pypandoc          # Interface Python pour Pandoc
flet              # Framework d'interface moderne
fastapi           # Framework web moderne
uvicorn[standard] # Serveur ASGI
python-multipart  # Support uploads de fichiers
aiofiles          # Opérations asynchrones sur fichiers
```

## 🔧 Configuration avancée

### Variables d'environnement

- `PANDOC_PATH` : Chemin personnalisé vers Pandoc
- `WKHTMLTOPDF_PATH` : Chemin personnalisé vers wkhtmltopdf

### Formats personnalisés

L'application supporte l'ajout de formats personnalisés via Pandoc. Consultez la [documentation Pandoc](https://pandoc.org/MANUAL.html) pour plus d'informations.

## 🐛 Dépannage

### Erreur "Pandoc non trouvé"
```bash
# Vérifier l'installation
pandoc --version

# Ubuntu/Debian
sudo apt install pandoc

# macOS
brew install pandoc
```

### Erreur "wkhtmltopdf non trouvé"
```bash
# Ubuntu/Debian
sudo apt install wkhtmltopdf

# macOS
brew install wkhtmltopdf
```

### Problème de permissions
```bash
# Donner les permissions d'exécution
chmod +x app_flet.py
```

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/nouvelle-fonctionnalite`)
3. Committer les changements (`git commit -am 'Ajouter nouvelle fonctionnalité'`)
4. Pousser la branche (`git push origin feature/nouvelle-fonctionnalite`)
5. Ouvrir une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 🙏 Remerciements

- [Pandoc](https://pandoc.org/) pour le moteur de conversion
- [Flet](https://flet.dev/) pour le framework d'interface moderne
- [FastAPI](https://fastapi.tiangolo.com/) pour l'API web
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) pour l'interface legacy

## 📞 Support

Pour toute question ou problème :
1. Consultez la [documentation](TODO.md)
2. Vérifiez les [issues GitHub](https://github.com/your-repo/issues)
3. Ouvrez une nouvelle issue si nécessaire

---

**Développé avec ❤️ en Python**
# pdfconverter_with_flet
