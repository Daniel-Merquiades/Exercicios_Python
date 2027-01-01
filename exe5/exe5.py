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


Pontos a melhorar segundo a IA:
Você cria set(filmes) duas vezes. É mais claro criar o conjunto uma vez e reutilizá-lo.
len(set(filmes)) conta filmes diferentes, não todos os filmes digitados. O título da mensagem poderia deixar isso explícito.
O programa aceita nomes vazios.
Conjuntos não garantem uma ordem específica. Além disso, "Duna" e "duna" são considerados valores diferentes.


Possíveis atualizações:

Rejeitar nomes vazios e pedir o nome novamente.
Tratar maiúsculas e minúsculas como iguais, para que "Duna" e "duna" não contem como filmes diferentes.
Exibir também quantas entradas foram digitadas ao todo e quantas eram duplicatas.

'''