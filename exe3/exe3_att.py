def mostrar_filmes(filmes):
    print("\nLista de filmes:")
    for indice, filme in enumerate(filmes, start=1):
        print(f"{indice} - {filme}")


while True:
    try:
        qtd_filmes = int(input("Quantos filmes deseja cadastrar? "))
        if qtd_filmes <= 0:
            print("A quantidade deve ser maior que zero.")
            continue
    except ValueError:
        print("Insira uma quantidade numérica válida.")
        continue

    filmes = []

    for i in range(qtd_filmes):
        filme = input(f"Nome do filme {i + 1}: ").strip()

        while not filme:
            print("O nome não pode ficar vazio.")
            filme = input(f"Nome do filme {i + 1}: ").strip()

        filmes.append(filme)

    mostrar_filmes(filmes)

    while True:
        continuar = input("Deseja cadastrar outra lista? ").strip().lower()

        if continuar in ("sim", "s"):
            break
        elif continuar in ("não", "nao", "n"):
            exit()
        else:
            print("Responda com sim ou não.")


# Versão com atualizações da ia, o break da pergunta de repetição volta ao loop principal para cadastrar outra lista; exit() encerra o programa quando a resposta é “não”.