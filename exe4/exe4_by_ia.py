produtos = []
precos = []

for numero in range(1, 4):
    produto = input(f"Digite o nome do produto {numero}: ").strip()
    produtos.append(produto)

    while True:
        try:
            preco = float(input(f"Digite o preço do produto {numero}: R$ "))
        except ValueError:
            print("Digite um preço numérico.")
            continue

        if preco <= 0:
            print("O preço deve ser maior que zero.")
            continue

        precos.append(preco)
        break

print("=" * 40)

for produto, preco in zip(produtos, precos):
    print(f"{produto} - R$ {preco:.2f}")

total = sum(precos)
print(f"Preço total: R$ {total:.2f}")

"""
No código da IA é possivel observar que o for in range faz o trabalho melhor do que 3 variaveis diferentes, além de que o loop não fica no código todo apenas na parte necessária, ele utiliza o sum(precos) para somar as listas sem precisar criar uma nova váriavel.
"""