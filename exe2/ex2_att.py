# Atualizações sugeridas pela IA usando o While
while True:
    try:
        numero1 = float(input("Primeiro número: "))
        numero2 = float(input("Segundo número: "))
        operação = input("Operação (+, -, *, /) ou sair: ")

        if operação == "sair":
            print("Calculadora encerrada.")
            break

        if operação == "+":
            resultado = numero1 + numero2
        elif operação == "-":
            resultado = numero1 - numero2
        elif operação == "*":
            resultado = numero1 * numero2
        elif operação == "/":
            resultado = numero1 / numero2
        else:
            print("Operação inválida.")
            continue

        print(f"Resultado: {resultado:.3f}")
    except ValueError:
        print("Digite apenas números.")
    except ZeroDivisionError:
        print("Não é possível dividir por zero.")

# Com isso o usuário escolheria o momento de sair da calculadora 