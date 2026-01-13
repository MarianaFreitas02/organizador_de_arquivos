import os
import shutil

# 1. Defina a pasta que você quer organizar
# Dica: No Windows use barras duplas ou 'r' antes da string. Ex: r"C:\Users\SeuNome\Downloads"
caminho_downloads = r"C:\Users\mariana.freitas\Downloads" 

# 2. Defina as regras (Extensão -> Nome da Pasta)
regras = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Executaveis": [".exe", ".msi", ".bat"],
    "Code": [".py", ".js", ".html"],
    "Zipados": [".zip", ".rar", ".7z"]
}

def organizar():
    # Verifica todos os arquivos na pasta
    for arquivo in os.listdir(caminho_downloads):
        caminho_completo = os.path.join(caminho_downloads, arquivo)
        
        # Se for uma pasta, ignora
        if os.path.isdir(caminho_completo):
            continue

        # Pega a extensão do arquivo (ex: .pdf)
        _, extensao = os.path.splitext(arquivo)
        
        # Procura a extensão nas nossas regras
        moved = False
        for pasta, extensoes in regras.items():
            if extensao.lower() in extensoes:
                # Cria a subpasta se ela não existir
                pasta_destino = os.path.join(caminho_downloads, pasta)
                if not os.path.exists(pasta_destino):
                    os.makedirs(pasta_destino)
                
                # Move o arquivo
                shutil.move(caminho_completo, os.path.join(pasta_destino, arquivo))
                print(f"Movido: {arquivo} -> {pasta}")
                moved = True
                break
        
        # (Opcional) Se não caiu em nenhuma regra, move para "Outros"
        if not moved:
             pasta_outros = os.path.join(caminho_downloads, "Outros")
             if not os.path.exists(pasta_outros):
                 os.makedirs(pasta_outros)
             shutil.move(caminho_completo, os.path.join(pasta_outros, arquivo))

if __name__ == "__main__":
    organizar()
    print("Organização concluída!")