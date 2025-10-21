from cryptography.fernet import Fernet
import os

# 1- Carregar a chave de criptografia
def carregar_chave():
    return open("chave.key", "rb").read()

# 2- Descriptografar arquivo em um diretório
def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados_criptografados = file.read()
    dados_descriptografados = f.decrypt(dados_criptografados)
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados)

#3. Encontrar arquivos para descriptografar
def encontrar_arquivos(diretorio):
    arquivos_para_descriptografar = []
    for raiz, __, arquivos in os.walk(diretorio):
        for arquivo in arquivos:
            caminho = os.path.join(raiz, arquivo)
            if caminho != "descriptografador.py" and not caminho.endswith(".key") and not caminho.endswith("ME LEIA.txt"):
                arquivos_para_descriptografar.append(caminho)
    return arquivos_para_descriptografar

# Executar o descriptografador (main)
def main():
    chave = carregar_chave()
    arquivos  = encontrar_arquivos("test_files")
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)
    print("Descriptografia concluída com sucesso!")

if __name__ == "__main__":
    main()