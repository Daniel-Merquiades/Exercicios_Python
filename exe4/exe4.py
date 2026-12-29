while True:
    Pr1 = input("Digite o primeiro produto: ").strip()
    Pr2 = input("Digite o segundo produto: ").strip()
    Pr3 = input("Digite o terceiro produto: ").strip()
    try:
        val1 = int(input("Digite o valor do primeiro produto: "))
        if val1 <= 0:
            print("Não insira zero ou números negativos")
            continue
        val2 = int(input("Digite o valor do segundo produto: "))
        if val2 <= 0:
            print("Não insira zero ou números negativos")
            continue
        val3 = int(input("Digite o valor do terceiro produto: "))
        if val3 <= 0:
            print("Não insira zero ou números negativos")
            continue
    except ValueError:
        print("Apenas números por favor")
        continue
    print("="*40)
    Produtos = [Pr1,Pr2,Pr3]
    Preços = [val1,val2,val3]
    Total = val1 + val2 + val3

    for produto, preço in zip(Produtos, Preços):
        print("Produto:", produto,"Preço: R$",preço)
    print(f"Preço total = R${Total}")

    continuar = (str(input("Deseja repetir? ").strip().lower()))    
    if continuar in ("sim", "s"):
        continue
    elif continuar in ("nao", "não", "n"):
        break
    else:
        print("Apenas responda com sim ou não")
        break

"""
O código funciona bem com algumas inconsistências como deixar o local dos produtos vazio e mesmo assim funcionar, entretanto o exercício foi concluido

Pontos bons (ia):

usou zip(Produtos, Preços) corretamente para combinar os produtos com seus respectivos preços.

Tratou entradas que não podem ser convertidas para número com try/except ValueError.

Impediu preços iguais ou menores que zero.

Usou .strip().lower() para facilitar a leitura da resposta sobre repetir.

A opção de repetir permite fazer novos cadastros sem reiniciar o programa manualmente.


Pontos a melhorar (ia):

int() só aceita valores inteiros. Para preços com centavos, use float().

Se um preço for inválido, o continue reinicia o cadastro inteiro, incluindo os nomes. Dá para pedir o preço novamente sem perder o que já foi digitado.

Os nomes podem ser deixados vazios. Você poderia validar isso também.

Por convenção, nomes de variáveis em Python começam com minúscula e usam snake_case: produtos, precos, total.

str(input(...)) é redundante porque input() já retorna texto.

Se a resposta para “Deseja repetir?” for inválida, o programa avisa, mas encerra. Uma alternativa seria perguntar novamente.
"""