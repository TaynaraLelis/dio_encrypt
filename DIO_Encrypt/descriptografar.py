from cryptography.fernet import Fernet
import os


def carregar_chave():
    with open("chave.key", "rb") as chave_file:
        return chave_file.read()


def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
    dados_descriptografados = f.decrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados)


def encontrar_arquivos(diretorio):
    lista = []
    arquivos_ignorados = {"ransomware.py", "descriptografar.py", "LEIA ISSO.txt"}
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome not in arquivos_ignorados and not nome.endswith(".key"):
                lista.append(caminho)
    return lista


def main():
    chave = carregar_chave()
    arquivos = encontrar_arquivos("test_files")
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)
    print("Arquivos restaurados com sucesso!")


if __name__ == "__main__":
    main()
