while True:
    try:
        qtdfilmes = (int(input("Quantos filmes deseja cadastrar? ")))
    except ValueError:
        print("Insira apenas números!")
        continue
    if qtdfilmes <= 0:
        print("Por favor, insira um número válido")
        continue
    Filmes = [(str(input("Nome do filme : "))) for i in range(qtdfilmes)]
    for indice, Filmes in enumerate(Filmes, start=1):
        print(indice, Filmes)
    continuar = (str(input("Deseja repetir? ").strip().lower()))    
    if continuar in ("sim", "s"):
        continue
    elif continuar in ("nao", "não", "n"):
        break
    else:
        print("Apenas responda com sim ou não")
        break