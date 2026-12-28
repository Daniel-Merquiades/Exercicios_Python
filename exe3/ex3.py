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

    # O código pede uma quantidade de filmes que o usuário quer adicionar, logo após pede os nomes dos filmes, por fim mostra os filmes em ordem de lista, caso o usuário queira inserir novamente outros filmes basta apenas dizer sim, caso o contrário digite não. O código funciona perfeitamente e utiliza o enumerate() de forma correta, o exercício foi proposto que utilizasse a função def para deixar o código mais organizado, entretanto acabei não observando essa requisição pedida na tarefa e não inseri essa função no código.