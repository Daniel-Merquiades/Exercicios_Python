#Calculadora simples com 4 operações 
try:
    numero1 = (float(input("Digite o primeiro número: ")))
except ValueError:
    print("Você deve digitar apenas números")
    exit()
try:
    numero2 = (float(input("Digite o segundo número: ")))
except ValueError:
    print("Você deve digitar apenas números")
    exit() 
try:
    operação = (str(input("Digite uma operação entre +,-,*,/: ")))
    if operação == "+":
        resultado = numero1 + numero2
        print(f"O valor é {resultado:.3f}")
    elif operação == "-":
        resultado = numero1 - numero2
        print(f"O valor é {resultado:.3f}")
    elif operação == "*":
        resultado = numero1 * numero2
        print(f"O valor é {resultado:.3f}")
    elif operação == "/":
        resultado = numero1 / numero2
        print(f"O valor é {resultado:.3f}")   
    else:
        print("Apenas digite as operações mencionadas! Qualquer outra coisa será invalidada")
except ZeroDivisionError:
    print("Não é possível dividir por zero.")


# A ia elogiou o código e disse que está funcionando perfeitamente ao que ela pediu, entretanto o código poderia ficar menor usando o if dessa maneira:                       if operação not in "+-*/": print("Operação inválida."), exit().
