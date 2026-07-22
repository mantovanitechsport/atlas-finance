from database import (
    criar_banco,
    cadastrar_receita,
    cadastrar_despesa,
    listar_receitas,
    listar_despesas,
    total_receitas,
    total_despesas,
    pesquisar_receitas
)

criar_banco()

while True:
    print("\n==============================")
    print("🚀 ATLAS FINANCE")
    print("==============================")
    print("1 - Cadastrar Receita")
    print("2 - Cadastrar Despesa")
    print("3 - Listar Receitas")
    print("4 - Listar Despesas")
    print("5 - Resumo Financeiro")
    print("6 - Pesquisar Receita")
    print("7 - Sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        descricao = input("Descrição da receita: ")
        valor = float(input("Valor: "))
        categoria = input("Categoria: ")
        data = input("Data: ")
        cadastrar_receita(descricao, valor, categoria, data)

    elif opcao == "2":
        descricao = input("Descrição da despesa: ")
        valor = float(input("Valor: "))
        categoria = input("Categoria: ")
        data = input("Data: ")
        cadastrar_despesa(descricao, valor, categoria, data)

    elif opcao == "3":
        receitas = listar_receitas()

        print("\n===== RECEITAS =====")

        if len(receitas) == 0:
            print("Nenhuma receita cadastrada.")
        else:
            for receita in receitas:
                print("--------------------------")
                print(f"ID: {receita[0]}")
                print(f"Descrição: {receita[1]}")
                print(f"Valor: R$ {receita[2]:.2f}")
                print(f"Categoria: {receita[3]}")
                print(f"Data: {receita[4]}")

    elif opcao == "4":
        despesas = listar_despesas()

        print("\n===== DESPESAS =====")

        if len(despesas) == 0:
            print("Nenhuma despesa cadastrada.")
        else:
            for despesa in despesas:
                print("--------------------------")
                print(f"ID: {despesa[0]}")
                print(f"Descrição: {despesa[1]}")
                print(f"Valor: R$ {despesa[2]:.2f}")
                print(f"Categoria: {despesa[3]}")
                print(f"Data: {despesa[4]}")

    elif opcao == "5":
        receitas = total_receitas()
        despesas = total_despesas()
        saldo = receitas - despesas

        print("\n==============================")
        print("📊 RESUMO FINANCEIRO")
        print("==============================")
        print(f"Total de Receitas : R$ {receitas:.2f}")
        print(f"Total de Despesas : R$ {despesas:.2f}")
        print("------------------------------")
        print(f"Saldo Atual       : R$ {saldo:.2f}")

    elif opcao == "6":
        texto = input("Pesquisar: ")

        receitas = pesquisar_receitas(texto)

        print("\n===== RESULTADO =====")

        if len(receitas) == 0:
            print("Nenhuma receita encontrada.")
        else:
            for receita in receitas:
                print("--------------------------")
                print(f"ID: {receita[0]}")
                print(f"Descrição: {receita[1]}")
                print(f"Valor: R$ {receita[2]:.2f}")
                print(f"Categoria: {receita[3]}")
                print(f"Data: {receita[4]}")

    elif opcao == "7":
        print("Até logo!")
        break

    else:
        print("Opção inválida!")
