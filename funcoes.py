# ""



def cadastro():
    nome = input("Digite o seu nome: ")
    cpf = input("Digite o seu CPF: ")

    if len(cpf) != 11:
        print("Mente pra mim, é o que eu gosto, quanto mais você me ilude mais eu te adoro...")
        return "cpf-invalido"
    else:
        bilhete = {
            "nome": nome,
            "cpf": cpf,
            "saldo": 0,
            "extrato": []
        }

    return bilhete

def opcoes():
    print("menu de opcões \n")
    print("1- Recarregar bilhete ")
    print("2- Passar na catraca ")
    print("3- Ver saldo ")
    print("4- Ver extrato ")
    print("5- Encerrar")

def recarga(bilhete):
    valor = input("Indique o valor que deseja recarregar no seu bilhete: ")

    if not valor.isdigit():
        print("Valor errado")
        return
    
    
    valor_float = float(valor)

    if valor_float <= 0:
        print("valor de recarga deve ser maior que 0")
        return

    bilhete["saldo"] += valor_float
    bilhete["extrato"].append(f"depósito R$ {valor_float}")
    print("Recarga realizada com sucesso")
    print (f"+R${valor}")                

def verificar_saldo(bilhete):
    print(f"saldo atual R$ {bilhete["saldo"]}")


def passada(bilhete):
    valor = 4.44

    valor_int = valor

    if valor_int >= 4.40:
        bilhete["saldo"] -= valor_int
        print("Você passou, boa viagem ")
        print(f"O seu saldo atual agora é de {bilhete["saldo"]}")
    else: 
        print("Ta duro dorme, volte quando possuir saldo")
    
def ver_extrato(conta):
    if len(conta["extrato"]) <=0 :
        print("nenhuma movimentção reigistrada recentemente")
    else:
        for registro in conta["extrato"]:
            print(registro)