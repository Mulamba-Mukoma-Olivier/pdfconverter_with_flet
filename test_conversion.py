import pypandoc
import os

input_file = "test.txt"
output_formats = ["pdf", "docx", "html", "rtf"]

for fmt in output_formats:
    output_file = f"test.{fmt}"
    try:
        if fmt == "pdf":
            pypandoc.convert_file(input_file, to=fmt, format='markdown', outputfile=output_file, extra_args=['--pdf-engine', 'wkhtmltopdf'])
        else:
            pypandoc.convert_file(input_file, to=fmt, format='markdown', outputfile=output_file)
        print(f"Succès: {input_file} -> {output_file}")
    except Exception as e:
        print(f"Erreur pour {fmt}: {e}")