import time  

def fazer_id():
    nome = input("Qual o seu nome? ")
    idade = input("Qual é sua idade? ")

    if nome == "" or idade == "":
        print("Erro: Por favor, preencha ambos os campos (nome, idade).") 
        return False
    else:
        idade = int(idade)  
        if idade < 18:
            print("Acesso negado, não aceitamos menores de idade, volte quando tiver 18  =)")
            return False
            
        else:
            nacionalidade = input("E por final, qual a sua nacionalidade? ")
            print("\nInformações coletadas: nome:", nome, "|idade:", idade, "|nacionalidade:", nacionalidade)
    return True

def fazer_login():
    gmail = input("Escolha um gmail, de preferência o que você mais usa: ")  
    senha = input("Agora escolha uma senha, tente utilizar números e caracteres especiais: ")  

    if gmail == "" or senha == "":
        print("Erro: Por favor, preencha ambos os campos (usuário e senha).")
    else:
        print("Login realizado com sucesso!")



verificador = fazer_id()
if verificador:

    time.sleep(3)

    print("Certo, prosseguindo para próxima etapa do cadastro, me diga o nome de seus pais")

    nome_do_pai = input("Qual o nome do seu pai? ")
    nome_do_mae = input("Qual o nome de sua mãe? ")

    print("Nome de pai e mãe OK.")
    time.sleep(2)

    print("Ok, tudo pronto, vamos fazer o login, coloque seu gmail e senha")

    fazer_login()