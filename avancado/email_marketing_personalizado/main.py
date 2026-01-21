import pandas
import smtplib
import sys
from os import system as s
from time import sleep
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def main():
    s("cls")
    print("Logando no servidor de E-Mails 🛜")

    # DADOS DOS CLIENTES #################################################################################
    CSV_CLIENTS = "clients.csv"  # Database com informações de clientes, nome, e-mail, produto
    CLIENTS_TABLE = pandas.read_csv(CSV_CLIENTS)  # Lendo a tabela de dados do cliente com o Pandas
    ######################################################################################################

    # MANIPULANDO O TEXTO A SER ENVIADO ##################################################################
    TEMPLATE_HTML = "template.html"  # Caminho do arquivo HTML a ser transformado em e-mail
    ######################################################################################################

    # LOGIN NO SERVIDOR ##############################################################################
    EMAIL = "ptbbiel123@gmail.com"  # E-mail de login no app de e-mail
    LOGIN_PASSWORD = "lcbr qitl andh bvok"  # Senha única de login no app de e-mail

    SERVER = "smtp.gmail.com"  # Servidor do gmail
    PORT = 587  # Porta de login do servidor

    try:
        server_ = smtplib.SMTP(SERVER, PORT)  # Criando o objeto do smtplib
        server_.starttls()  # Iniciando a criptografia do smtplib
        server_.login(EMAIL, LOGIN_PASSWORD)  # Logando no servidor do gmail
    except TypeError:
        s("cls")
        print("E-mail ou senha de login no App de emails incorreto ❌")
        sleep(3)
        s("cls")

        sys.exit()
    except AttributeError:
        s("cls")
        print("Ocorreu um erro ao logar no servidor de emails ❌")
        sleep(3)
        s("cls")

        sys.exit()

    s("cls")
    print(f"Login feito com sucesso ✅")
    sleep(3)
    s("cls")
    ##################################################################################################

    with open(TEMPLATE_HTML, "r", encoding="utf8") as f:
        BRUTE_TEMPLATE = f.read()  # Lendo o arquivo HTML
        print(f"Enviando mensagens 📨")
        
        for index, line in CLIENTS_TABLE.iterrows():
            name = line["nome"]  # Extraindo o nome do cliente da database
            user_email = line["email"]  # Extraindo o email do cliente da database
            product = line["produto_interesse"]  # Extraindo o produto do cliente da database
            
            # PERSONALIZANDO TEXTO ###################################################################
            body_template = BRUTE_TEMPLATE.replace("{name}", name)  # Substituindo o placeholder do nome do cliente na mensagem personalizada
            body_template = body_template.replace("{product}", product)  # Substituindo o placeholder do produto do cliente na mensagem personalizada
            ##########################################################################################

            # CRIA E ENVELOPA A MENSAGEM PERSONALIZADA ###############################################
            msg = MIMEMultipart()  # Cria o envelope a ser utilizado
            msg["Subject"] = f"Olá {name}, Oferta Especial para você: {product}"  # Criando o assunto da mensagem
            msg["From"] = EMAIL  # Assinando o email/envelope
            msg["To"] = user_email  # Destinatário
            ##########################################################################################

            # GUARDA A CARTA NO ENVELOPE #############################################################
            msg.attach(MIMEText(body_template, "html"))  # Transforma o arquivo HTML em um formato de mensagem que possa ser enviado por e-mail
            server_.sendmail(msg["From"], msg["To"], msg.as_string())  # Usa o server já logado, para enviar a mensagem
    
        s("cls")
        print("Mensagens enviadas com sucesso ✅")
        sleep(3)
        s("cls")
    server_.quit()  # Deslogando do servidor SMTP     
    
    sys.exit()


if __name__ == "__main__":
    main()
######################################################################################################