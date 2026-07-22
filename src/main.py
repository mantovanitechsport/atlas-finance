from database import (
    criar_banco,
    cadastrar_receita,
    cadastrar_despesa,
    listar_receitas,
    listar_despesas,
    editar_receita,
    editar_despesa,
    excluir_receita,
    excluir_despesa,
    total_receitas,
    total_despesas,
    pesquisar_receitas,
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
    print("7 - Editar Receita")
    print("8 - Editar Despesa")
    print("9 - Excluir Receita")
    print("10 - Excluir Despesa")
    print("11 - Sair")

    opcao = input("\nEscolha uma opção: ")

    # ==========================
    # CADASTRAR RECEITA
    # ==========================
    if opcao == "1":
        descricao = input("Descrição da receita: ")
        categoria = input("Categoria: ")
        data = input("Data (dd/mm/aaaa): ")
        valor = float(input("Valor: "))

        cadastrar_receita(descricao, categoria, data, valor)

    # ==========================
    # CADASTRAR DESPESA
    # ==========================
    elif opcao == "2":
        descricao = input("Descrição da despesa: ")
        categoria = input("Categoria: ")
        data = input("Data (dd/mm/aaaa): ")
        valor = float(input("Valor: "))

        cadastrar_despesa(descricao, categoria, data, valor)

    # ==========================
    # LISTAR RECEITAS
    # ==========================
    elif opcao == "3":
        receitas = listar_receitas()

        print("\n===== RECEITAS =====")

        if not receitas:
            print("Nenhuma receita cadastrada.")
        else:
            for receita in receitas:
                print("--------------------------")
                print(f"ID: {receita[0]}")
                print(f"Descrição: {receita[1]}")
                print(f"Categoria: {receita[2]}")
                print(f"Data: {receita[3]}")
                print(f"Valor: R$ {receita[4]:.2f}")

    # ==========================
    # LISTAR DESPESAS
    # ==========================
    elif opcao == "4":
        despesas = listar_despesas()

        print("\n===== DESPESAS =====")

        if not despesas:
            print("Nenhuma despesa cadastrada.")
        else:
            for despesa in despesas:
                print("--------------------------")
                print(f"ID: {despesa[0]}")
                print(f"Descrição: {despesa[1]}")
                print(f"Categoria: {despesa[2]}")
                print(f"Data: {despesa[3]}")
                print(f"Valor: R$ {despesa[4]:.2f}")

    # ==========================
    # RESUMO FINANCEIRO
    # ==========================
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

    # ==========================
    # PESQUISAR RECEITA
    # ==========================
    elif opcao == "6":
        texto = input("Pesquisar: ")

        receitas = pesquisar_receitas(texto)

        print("\n===== RESULTADO =====")

        if not receitas:
            print("Nenhuma receita encontrada.")
        else:
            for receita in receitas:
                print("--------------------------")
                print(f"ID: {receita[0]}")
                print(f"Descrição: {receita[1]}")
                print(f"Categoria: {receita[2]}")
                print(f"Data: {receita[3]}")
                print(f"Valor: R$ {receita[4]:.2f}")

    # ==========================
    # EDITAR RECEITA
    # ==========================
    elif opcao == "7":
        id_receita = int(input("ID da receita: "))
        descricao = input("Nova descrição: ")
        categoria = input("Nova categoria: ")
        data = input("Nova data (dd/mm/aaaa): ")
        valor = float(input("Novo valor: "))

        editar_receita(id_receita, descricao, categoria, data, valor)

    # ==========================
    # EDITAR DESPESA
    # ==========================
    elif opcao == "8":
        id_despesa = int(input("ID da despesa: "))
        descricao = input("Nova descrição: ")
        categoria = input("Nova categoria: ")
        data = input("Nova data (dd/mm/aaaa): ")
        valor = float(input("Novo valor: "))

        editar_despesa(id_despesa, descricao, categoria, data, valor)

    # ==========================
    # EXCLUIR RECEITA
    # ==========================
    elif opcao == "9":
        id_receita = int(input("ID da receita: "))
        excluir_receita(id_receita)

    # ==========================
    # EXCLUIR DESPESA
    # ==========================
    elif opcao == "10":
        id_despesa = int(input("ID da despesa: "))
        excluir_despesa(id_despesa)

    # ==========================
    # SAIR
    # ==========================
    elif opcao == "11":
        print("Até logo!")
        break

    else:
        print("Opção inválida!")