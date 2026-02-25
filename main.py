from financeiro import *

def menu():
    while True:
        print("\n--- CONTROLE FINANCEIRO ---")
        print("1 - Adicionar Receita")
        print("2 - Adicionar Despesa")
        print("3 - Listar Lançamentos")
        print("4 - Ver Saldo")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            descricao = input("Descrição: ")
            valor = float(input("Valor: "))
            adicionar_lancamento("receita", descricao, valor)

        elif opcao == "2":
            descricao = input("Descrição: ")
            valor = float(input("Valor: "))
            adicionar_lancamento("despesa", descricao, valor)

        elif opcao == "3":
            for item in listar_lancamentos():
                print(item)

        elif opcao == "4":
            print("Saldo atual:", calcular_saldo())

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()