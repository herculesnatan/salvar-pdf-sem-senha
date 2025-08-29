import PyPDF2

# Caminho do PDF com senha
arquivo_pdf = "TP1-TRABALHO.pdf"
# PDF de saída (sem senha)
saida_pdf = "PDF_SEM_SENHA.pdf"

# Senha do PDF
senha = "CIC0197UNB"

# Abrindo o PDF
with open(arquivo_pdf, "rb") as f:
    leitor = PyPDF2.PdfReader(f)

    if leitor.decrypt(senha):
        escritor = PyPDF2.PdfWriter()

        for pagina in leitor.pages:
            escritor.add_page(pagina)

        with open(saida_pdf, "wb") as saida:
            escritor.write(saida)

        print("PDF salvo sem senha em:", saida_pdf)
