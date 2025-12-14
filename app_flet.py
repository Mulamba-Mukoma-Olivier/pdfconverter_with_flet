#!/usr/bin/env python3
"""
Convertisseur de formats de fichiers - Version Flet
Interface moderne avec Flet pour la conversion de fichiers
"""

import flet as ft
import pypandoc
import os
import platform
import subprocess
import tempfile
from pathlib import Path
import threading
from datetime import datetime

def check_dependencies():
    """Vérifie que les dépendances système sont installées"""
    missing = []
    try:
        subprocess.run(['pandoc', '--version'], capture_output=True, check=True)
        print("✅ Pandoc détecté")
    except (subprocess.CalledProcessError, FileNotFoundError):
        missing.append('Pandoc')

    try:
        subprocess.run(['wkhtmltopdf', '--version'], capture_output=True, check=True)
        print("✅ wkhtmltopdf détecté")
    except (subprocess.CalledProcessError, FileNotFoundError):
        missing.append('wkhtmltopdf')

    return missing

def get_input_format(input_file: str) -> str:
    """Détermine le format d'entrée basé sur l'extension"""
    ext = Path(input_file).suffix.lower()
    format_map = {
        '.txt': 'plain',
        '.md': 'markdown',
        '.docx': 'docx',
        '.odt': 'odt',
        '.rtf': 'rtf',
        '.html': 'html',
        '.epub': 'epub'
    }
    return format_map.get(ext, 'plain')

def convert_file_async(page: ft.Page, input_file: str, output_format: str, result_callback):
    """Convertit un fichier dans un thread séparé"""
    try:
        if not Path(input_file).exists():
            page.call_later(lambda: result_callback(False, f"Fichier non trouvé : {input_file}"))
            return
        
        input_format = get_input_format(input_file)
        base, ext = os.path.splitext(input_file)
        output_file = f"{base}.{output_format}"
        
        # Arguments supplémentaires pour PDF
        extra_args = []
        if output_format == "pdf":
            system = platform.system()
            if system == "Windows":
                extra_args = ['--pdf-engine', 'wkhtmltopdf']
            else:
                extra_args = ['--pdf-engine', 'wkhtmltopdf']
        
        # Conversion
        pypandoc.convert_file(
            input_file, 
            to=output_format, 
            format=input_format,
            outputfile=output_file,
            extra_args=extra_args
        )
        
        # Callback de succès
        page.call_later(lambda: result_callback(True, f"✅ Fichier converti avec succès !\n📁 {os.path.basename(output_file)}"))
        
    except Exception as e:
        # Callback d'erreur
        page.call_later(lambda: result_callback(False, f"❌ Erreur lors de la conversion :\n{str(e)}"))

def main(page: ft.Page):
    """Interface principale de l'application Flet"""
    page.title = "🔄 Convertisseur de Formats de Fichiers"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window_width = 600
    page.window_height = 700
    # page.window_center()  # Removed as it's not available in current Flet version
    
    # Variables d'état
    selected_file = None
    is_converting = False
    
    # Vérification des dépendances
    missing_deps = check_dependencies()
    
    def result_callback(success: bool, message: str):
        """Callback pour les résultats de conversion"""
        nonlocal is_converting
        is_converting = False
        
        result_text.color = ft.Colors.GREEN if success else ft.Colors.RED
        result_text.value = message
        result_text.update()
        
        # Réactiver le bouton
        convert_button.disabled = False
        convert_button.update()
        
        # Réactiver la sélection de fichier
        file_picker.disabled = False
        file_picker.update()
    
    def on_file_picked(e: ft.FilePickerResultEvent):
        """Gestionnaire pour la sélection de fichier"""
        nonlocal selected_file
        if e.files:
            selected_file = e.files[0].path
            file_name_text.value = f"📄 {os.path.basename(selected_file)}"
            file_name_text.update()
            result_text.value = "Prêt pour la conversion"
            result_text.color = ft.Colors.BLUE_GREY_700
            result_text.update()
    
    def convert_click(e):
        """Gestionnaire pour le bouton de conversion"""
        nonlocal selected_file, is_converting
        
        if is_converting:
            return
            
        if not selected_file:
            result_text.value = "❌ Veuillez sélectionner un fichier d'abord"
            result_text.color = ft.Colors.RED
            result_text.update()
            return
        
        # Vérifier le format de sortie
        output_format = output_format_dropdown.value
        if not output_format:
            result_text.value = "❌ Veuillez sélectionner un format de sortie"
            result_text.color = ft.Colors.RED
            result_text.update()
            return
        
        # Désactiver l'interface pendant la conversion
        is_converting = True
        convert_button.disabled = True
        convert_button.update()
        
        file_picker.disabled = True
        file_picker.update()
        
        result_text.value = "⏳ Conversion en cours..."
        result_text.color = ft.Colors.ORANGE
        result_text.update()
        
        # Lancer la conversion dans un thread séparé
        thread = threading.Thread(
            target=convert_file_async,
            args=(page, selected_file, output_format, result_callback)
        )
        thread.daemon = True
        thread.start()
    
    def clear_file(e):
        """Efface la sélection de fichier"""
        nonlocal selected_file
        selected_file = None
        file_name_text.value = "Aucun fichier sélectionné"
        file_name_text.update()
        result_text.value = ""
        result_text.update()
    
    def open_folder(e):
        """Ouvre le dossier de destination"""
        try:
            if platform.system() == "Windows":
                os.startfile(os.path.dirname(os.path.abspath(selected_file)) if selected_file else ".")
            elif platform.system() == "Darwin":  # macOS
                subprocess.run(["open", os.path.dirname(os.path.abspath(selected_file)) if selected_file else "."])
            else:  # Linux
                subprocess.run(["xdg-open", os.path.dirname(os.path.abspath(selected_file)) if selected_file else "."])
        except Exception as ex:
            page.snack_bar = ft.SnackBar(
                content=ft.Text(f"Impossible d'ouvrir le dossier : {str(ex)}"),
                bgcolor=ft.Colors.RED
            )
            page.snack_bar.open = True
            page.update()
    
    # Widgets de l'interface
    title = ft.Text(
        "🔄 Convertisseur de Formats de Fichiers",
        size=24,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER,
        color=ft.Colors.INDIGO_600
    )
    
    # Alerte pour les dépendances manquantes
    if missing_deps:
        deps_alert = ft.AlertDialog(
            title=ft.Text("⚠️ Dépendances manquantes"),
            content=ft.Text(
                f"Les dépendances suivantes ne sont pas installées :\n"
                f"{', '.join(missing_deps)}\n\n"
                f"Consultez : https://pandoc.org/installing.html"
            ),
            actions=[
                ft.TextButton("OK", on_click=lambda e: page.close(deps_alert))
            ]
        )
        page.dialog = deps_alert
        deps_alert.open = True
        page.update()
    
    # Sélection de fichier
    file_picker = ft.FilePicker(on_result=on_file_picked)
    page.overlay.append(file_picker)
    
    file_section = ft.Container(
        content=ft.Column([
            ft.Text("📁 Sélectionnez un fichier à convertir", size=16, weight=ft.FontWeight.BOLD),
            ft.Row([
                ft.ElevatedButton(
                    "📂 Choisir un fichier",
                    icon=ft.Icons.FOLDER_OPEN,
                    on_click=lambda e: file_picker.pick_files(allow_multiple=False)
                ),
                ft.IconButton(
                    icon=ft.Icons.CLEAR,
                    tooltip="Effacer la sélection",
                    on_click=clear_file
                )
            ], alignment=ft.MainAxisAlignment.CENTER),
            ft.Container(
                content=ft.Text("Aucun fichier sélectionné", size=14),
                margin=ft.margin.only(top=10),
                padding=ft.padding.all(10),
                bgcolor=ft.Colors.GREY_100,
                border_radius=10
            )
        ]),
        margin=ft.margin.all(20),
        padding=ft.padding.all(20),
        border=ft.border.all(1, ft.Colors.GREY_300),
        border_radius=10
    )
    
    # Nom du fichier sélectionné
    file_name_text = ft.Text("Aucun fichier sélectionné", size=14, color=ft.Colors.BLUE_GREY_700)
    file_section.content.controls[2].content = file_name_text
    
    # Format de sortie
    output_format_dropdown = ft.Dropdown(
        label="📋 Format de sortie",
        hint_text="Choisissez le format de destination",
        options=[
            ft.dropdown.Option("pdf", "📄 PDF"),
            ft.dropdown.Option("docx", "📝 Microsoft Word"),
            ft.dropdown.Option("odt", "📋 OpenDocument Text"),
            ft.dropdown.Option("txt", "📃 Texte brut"),
            ft.dropdown.Option("html", "🌐 HTML"),
            ft.dropdown.Option("rtf", "📰 Rich Text Format"),
            ft.dropdown.Option("epub", "📚 EPUB")
        ],
        width=300,
        value="pdf"
    )
    
    format_section = ft.Container(
        content=ft.Column([
            ft.Text("🎯 Format de destination", size=16, weight=ft.FontWeight.BOLD),
            output_format_dropdown
        ]),
        margin=ft.margin.symmetric(horizontal=20),
        padding=ft.padding.all(20),
        border=ft.border.all(1, ft.Colors.GREY_300),
        border_radius=10
    )
    
    # Boutons d'action
    convert_button = ft.ElevatedButton(
        "🚀 Convertir",
        icon=ft.Icons.PLAY_ARROW,
        width=200,
        height=50,
        on_click=convert_click,
        bgcolor=ft.Colors.INDIGO_500,
        color=ft.Colors.WHITE
    )
    
    action_buttons = ft.Row([
        convert_button,
        ft.IconButton(
            icon=ft.Icons.FOLDER_OPEN,
            tooltip="Ouvrir le dossier",
            on_click=open_folder
        )
    ], alignment=ft.MainAxisAlignment.CENTER, spacing=10)
    
    action_section = ft.Container(
        content=ft.Column([
            ft.Text("🎬 Actions", size=16, weight=ft.FontWeight.BOLD),
            action_buttons
        ]),
        margin=ft.margin.symmetric(horizontal=20),
        padding=ft.padding.all(20),
        border=ft.border.all(1, ft.Colors.GREY_300),
        border_radius=10
    )
    
    # Zone de résultat
    result_text = ft.Text("", size=14, text_align=ft.TextAlign.CENTER)
    
    result_section = ft.Container(
        content=ft.Column([
            ft.Text("📊 Résultat", size=16, weight=ft.FontWeight.BOLD),
            ft.Container(
                content=result_text,
                padding=ft.padding.all(15),
                bgcolor=ft.Colors.GREEN_50,
                border_radius=10,
                margin=ft.margin.only(top=10)
            )
        ]),
        margin=ft.margin.all(20),
        padding=ft.padding.all(20),
        border=ft.border.all(1, ft.Colors.GREEN_200),
        border_radius=10
    )
    
    # Informations sur les formats supportés
    supported_formats = ft.Container(
        content=ft.Column([
            ft.Text("📚 Formats supportés", size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.INDIGO_600),
            ft.Text(
                "📤 Entrée : TXT, MD, DOCX, ODT, RTF, HTML, EPUB\n"
                "📥 Sortie : PDF, DOCX, ODT, TXT, HTML, RTF, EPUB",
                size=12,
                color=ft.Colors.GREY_700
            )
        ]),
        margin=ft.margin.symmetric(horizontal=20, vertical=10),
        padding=ft.padding.all(15),
        bgcolor=ft.Colors.INDIGO_50,
        border_radius=10
    )
    
    # Assemblage de l'interface
    page.add(
        ft.Column([
            title,
            ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
            file_section,
            format_section,
            action_section,
            result_section,
            supported_formats
        ], scroll=ft.ScrollMode.AUTO)
    )

if __name__ == "__main__":
    ft.app(target=main, view=ft.AppView.FLET_APP)
