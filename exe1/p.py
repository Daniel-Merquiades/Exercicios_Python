usuario = str(input("Digite o nome do usuário: ")).strip()
senha= str(input("Digite a senha do usuário: "))

entrada= str(input("Digite o nome do usuário para login: ")).strip()
if entrada != usuario:
    print("Usuário não encontrado.")
    exit()
senhaentrada= str(input("Digite a senha do usuário para login: "))
while senhaentrada != senha:
    print("Senha incorreta.")
    if input("Deseja tentar novamente? (s/n): ").lower() == 's':
        senhaentrada= str(input("Digite a senha do usuário para login: "))
        if senhaentrada != senha:
            print("Senha incorreta. Acesso negado.")
            exit()
        else:
            print("Acesso concedido.")
            continue
            
    else:
        print("Acesso negado.")
    exit()

qtdprodutos  = (int(input("Digite a quantidade de produtos: ")))
if qtdprodutos <= 0:
    print("A quantidade de produtos deve ser maior que zero.")
    exit()  
produtos = [(int(input("Digite o valor do produto: "))) for i in range(qtdprodutos)]
if any(preco <= 0 for preco in produtos):
    print("O valor do produto não pode ser zero ou negativo.")
    exit()
valordesconto = (int(input("Digite o valor do desconto de modo percentual (0-100): ")))
if not 0 <= valordesconto <= 100:
    print("O valor do desconto deve ser um número entre 0 e 100.")
    exit()
def calcular_desconto(preco, percentual):
    desconto = preco * (percentual / 100)
    return preco - desconto
def produto_economico(precos):
    menor_preco = min(precos)
    return menor_preco
def exibir_resultado(precos):
    menor_preco = produto_economico(precos)
    print('='*40)
    print(f"O produto mais econômico custa: R${menor_preco:.2f}")
    desconto = calcular_desconto(menor_preco, valordesconto)  
    print(f"Com desconto de {valordesconto}%, o preço final será: R${desconto:.2f}")
    print('='*40)
    precoscomdesconto = [calcular_desconto(preco, valordesconto) for preco in precos]
    print("Preços dos produtos com desconto aplicado:")
    for i in range(len(precoscomdesconto)):
        print(f"Produto {i+1}: R${precoscomdesconto[i]:.2f}")

print("*"*40)
print("Bem-vindo(a),", ' '.join(usuario).title())
print("*"*40)
print('-'*40)
print("Quantidade de produtos cadastrados:", qtdprodutos)
print('-'*40)
for i in range(qtdprodutos):
    print(f"Produto {i+1}: R${produtos[i]:.2f}")
exibir_resultado(produtos)
print('-'*40)


# O programa solicita o nome do usuário e a senha para login. Em seguida, solicita a quantidade de produtos e seus respectivos valores. O programa calcula o produto mais econômico e aplica um desconto percentual informado pelo usuário, exibindo os preços finais com desconto aplicado. 

