# ""

from funcoes import *

print("Bem vindo ao sistema TransParaty, aqui nós facilitamos o seu dia a dia")
print()
print()

while True:

    bilhete_viagens = cadastro()

    if bilhete_viagens == "cpf-invalido":
        continue
    while True:
        opcoes()
        opcao = input("Escolha uma opção ")


        match opcao:
            case "1": recarga(bilhete_viagens)
            case "2": passada(bilhete_viagens)
            case "3": verificar_saldo(bilhete_viagens)
            case "4": ver_extrato(bilhete_viagens)
            case "5":
                print("Encerrando, obrigado pelo acesso")
                break