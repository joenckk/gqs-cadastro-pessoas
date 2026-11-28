# Sistema de Cadastro de Pessoas

pessoas = []
op = 0

while op != 5:
    print("\n=========================")
    print(" CADASTRO DE PESSOAS")
    print("=========================")
    print("1 - Cadastrar pessoa")
    print("2 - Consultar pessoa")
    print("3 - Alterar pessoa")
    print("4 - Listar pessoas")
    print("5 - Sair")

    try:
        op = int(input("Escolha uma opcao: "))
    except ValueError:
        print("Digite uma opcao valida.")
        continue

    if op == 1:
        nome = input("Nome: ").strip()

        try:
            idade = int(input("Idade: "))
        except ValueError:
            print("Idade invalida.")
            continue

        email = input("E-mail: ").strip()

        if not nome or idade < 0 or not email:
            print("Dados invalidos.")
            continue

        pessoa = {
            "nome": nome,
            "idade": idade,
            "email": email
        }

        pessoas.append(pessoa)

        print("Pessoa cadastrada!")
        print("Nome:", nome)
        print("Idade:", idade)
        print("E-mail:", email)

        if idade >= 18:
            print("Situacao: Maior de idade")
        else:
            print("Situacao: Menor de idade")

    elif op == 2:
        busca = input("Nome para consultar: ").strip()
        achou = False

        for pessoa in pessoas:
            if pessoa["nome"].lower() == busca.lower():
                achou = True
                print("Nome:", pessoa["nome"])
                print("Idade:", pessoa["idade"])
                print("E-mail:", pessoa["email"])

                if pessoa["idade"] >= 18:
                    print("Situacao: Maior de idade")
                else:
                    print("Situacao: Menor de idade")

        if not achou:
            print("Nao encontrado.")

    elif op == 3:
        busca = input("Nome para alterar: ").strip()
        achou = False

        for pessoa in pessoas:
            if pessoa["nome"].lower() == busca.lower():
                achou = True

                print("Dados atuais:")
                print("Nome:", pessoa["nome"])
                print("Idade:", pessoa["idade"])
                print("E-mail:", pessoa["email"])

                nome = input("Novo nome: ").strip()

                try:
                    idade = int(input("Nova idade: "))
                except ValueError:
                    print("Idade invalida.")
                    break

                email = input("Novo e-mail: ").strip()

                if not nome or idade < 0 or not email:
                    print("Dados invalidos.")
                    break

                pessoa["nome"] = nome
                pessoa["idade"] = idade
                pessoa["email"] = email

                print("Pessoa alterada!")
                break

        if not achou:
            print("Nao encontrado.")

    elif op == 4:
        if not pessoas:
            print("Nenhuma pessoa cadastrada.")

        for pessoa in pessoas:
            print("Nome:", pessoa["nome"])
            print("Idade:", pessoa["idade"])
            print("E-mail:", pessoa["email"])
            print("-------------------------")

        print("Total:", len(pessoas))

    elif op == 5:
        print("Saindo...")

    else:
        print("Opcao invalida.")

print("Fim do programa")