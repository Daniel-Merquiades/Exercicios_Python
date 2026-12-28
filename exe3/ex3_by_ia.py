def mostrar_filmes(filmes):
    print("\nLista de filmes:")
    for indice, filme in enumerate(filmes, start=1):
        print(f"{indice} - {filme}")


qtd_filmes = int(input("Quantos filmes deseja cadastrar? "))

filmes = []

for i in range(qtd_filmes):
    filme = input(f"Nome do filme {i + 1}: ")
    filmes.append(filme)

mostrar_filmes(filmes)

# Versão do código utilizando a função def, ajuda a ficar mais organizado.