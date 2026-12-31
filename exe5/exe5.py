filmes = []

for numero in range(1, 6):
    nome_filme = input(f"Digite o nome do filme {numero}: ").strip()
    filmes.append(nome_filme)

print("Filmes cadastrados:")
for filme in set(filmes):
    print(f"- {filme}")
print(f"Quantidade de filmes cadastrados: {len(set(filmes))}")

'''
O código foi concluido, primeiro inserimos a lista para armazenar os filmes que serão inseridos pelo usuário, logo após faz o loop com o for, o append armazenará os filmes dentro da lista, após isso criamos outro loop para exibir ao terminal os filmes selecionados (excluindo os repetidos), e por ultimo mostramos quantos filmes foram iseridos com o comando len.
'''