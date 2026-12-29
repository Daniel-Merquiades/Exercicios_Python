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
    