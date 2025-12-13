import tkinter as tk
import customtkinter as ctk
from tkinter import filedialog, messagebox
import pypandoc
import os
import platform
import subprocess

def check_dependencies():
    missing = []
    try:
        subprocess.run(['pandoc', '--version'], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        missing.append('Pandoc')

    try:
        subprocess.run(['wkhtmltopdf', '--version'], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        missing.append('wkhtmltopdf')

    if missing:
        os_name = platform.system().lower()
        install_url = "https://pandoc.org/installing.html"
        if 'linux' in os_name:
            install_cmd = "sudo apt install pandoc wkhtmltopdf"
        elif 'darwin' in os_name:  # macOS
            install_cmd = "brew install pandoc wkhtmltopdf"
        elif 'windows' in os_name:
            install_cmd = "Téléchargez depuis https://pandoc.org/installing.html"
        else:
            install_cmd = "Visitez https://pandoc.org/installing.html"

        message = f"Dépendances manquantes : {', '.join(missing)}\n\nInstallez-les :\n{install_cmd}\n\nLien : {install_url}"
        messagebox.showerror("Dépendances manquantes", message)
        return False
    return True

class ConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Convertisseur de Formats de Fichiers")
        self.root.geometry("400x400")
        self.root.resizable(True, True)

        # Check dependencies
        if not check_dependencies():
            self.root.destroy()
            return

        # Center the window
        self.center_window()

        self.input_file = None

        # Main frame
        main_frame = ctk.CTkFrame(root)
        main_frame.pack(pady=20, padx=20, fill="both", expand=True)

        # Title
        title_label = ctk.CTkLabel(main_frame, text="Convertisseur de Formats de Fichiers", font=("Arial", 20, "bold"))
        title_label.pack(pady=(20, 10))

        # File selection frame
        file_frame = ctk.CTkFrame(main_frame)
        file_frame.pack(pady=10, padx=10, fill="x")

        self.select_button = ctk.CTkButton(file_frame, text="Sélectionner le Fichier d'Entrée", command=self.select_file, fg_color="#4CAF50", hover_color="#45a049")
        self.select_button.pack(pady=10)

        self.file_label = ctk.CTkLabel(file_frame, text="Aucun fichier sélectionné", font=("Arial", 12))
        self.file_label.pack(pady=(0, 10))

        # Format selection frame
        format_frame = ctk.CTkFrame(main_frame)
        format_frame.pack(pady=10, padx=10, fill="x")

        format_label = ctk.CTkLabel(format_frame, text="Format de Sortie :", font=("Arial", 12, "bold"))
        format_label.pack(pady=10)

        self.format_var = tk.StringVar(value="pdf")
        formats = ["pdf", "docx", "odt", "txt", "html", "rtf", "epub"]
        self.format_combo = ctk.CTkComboBox(format_frame, variable=self.format_var, values=formats, state="readonly")
        self.format_combo.pack(pady=(0, 10))

        # Convert button
        convert_label = ctk.CTkLabel(main_frame, text="Cliquez sur 'Convertir' pour lancer la conversion", font=("Arial", 10))
        convert_label.pack(pady=(10, 5))
        self.convert_button = ctk.CTkButton(main_frame, text="Convertir", command=self.convert, fg_color="#2196F3", hover_color="#1976D2", font=("Arial", 14, "bold"), height=40)
        self.convert_button.pack(pady=(0, 20))

        # Status label
        self.status_label = ctk.CTkLabel(main_frame, text="", font=("Arial", 12))
        self.status_label.pack()

    def center_window(self):
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def select_file(self):
        filetypes = [
            ("Tous les fichiers texte", "*.txt"),
            ("Documents Word", "*.docx"),
            ("Documents OpenDocument", "*.odt"),
            ("HTML", "*.html"),
            ("RTF", "*.rtf"),
            ("EPUB", "*.epub"),
            ("Tous les fichiers", "*.*")
        ]
        self.input_file = filedialog.askopenfilename(filetypes=filetypes)
        if self.input_file:
            ext = os.path.splitext(self.input_file)[1].lower()
            if ext == ".pdf":
                messagebox.showerror(
                    "Format non supporté",
                    "La conversion depuis PDF n'est pas supportée.\nUtilisez un fichier texte, Word ou ODT."
                )
                self.input_file = None
                return
            self.file_label.configure(text=os.path.basename(self.input_file))

    def convert(self):
        if not self.input_file:
            messagebox.showerror("Erreur", "Veuillez sélectionner un fichier d'entrée")
            return

        output_format = self.format_var.get()
        base, ext = os.path.splitext(self.input_file)
        ext = ext.lower()
        input_format = None
        if ext == ".txt":
            input_format = "plain"
        elif ext == ".md":
            input_format = "markdown"
        output_file = base + "." + output_format

        try:
            extra_args = []
            if output_format == "pdf":
                system = platform.system()
                if system == "Windows":
                    extra_args = ['--pdf-engine', 'wkhtmltopdf']
                else:
                    extra_args = ['--pdf-engine', 'wkhtmltopdf']
            pypandoc.convert_file(self.input_file, to=output_format, format=input_format, outputfile=output_file, extra_args=extra_args)
            self.status_label.configure(text=f"Converti en {os.path.basename(output_file)}")
            messagebox.showinfo("Succès", f"Fichier converti en {os.path.basename(output_file)}")
        except Exception as e:
            self.status_label.configure(text="Échec de la conversion")
            messagebox.showerror("Erreur", str(e))

if __name__ == "__main__":
    ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
    ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

    root = ctk.CTk()
    app = ConverterApp(root)
    root.mainloop()
