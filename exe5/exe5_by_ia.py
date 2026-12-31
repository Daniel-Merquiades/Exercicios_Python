filmes = []

for numero in range(1, 6):
    nome_filme = input(f"Digite o nome do filme {numero}: ").strip()
    filmes.append(nome_filme)

filmes_unicos = set(filmes)

print("Filmes sem repetição:")
for filme in filmes_unicos:
    print(f"- {filme}")

print(f"Quantidade de filmes diferentes: {len(filmes_unicos)}")