"""
Calculadora simples em Python
Autor: Richard Barsotti Silva

Este programa realiza as quatro operações matemáticas básicas:
soma, subtração, multiplicação e divisão.
"""


def somar(a, b):
    """Retorna a soma de dois números."""
    return a + b


def subtrair(a, b):
    """Retorna a subtração de dois números."""
    return a - b


def multiplicar(a, b):
    """Retorna a multiplicação de dois números."""
    return a * b


def dividir(a, b):
    """Retorna a divisão de dois números. Trata divisão por zero."""
    if b == 0:
        return "Erro: divisão por zero não é permitida."
    return a / b


def exibir_menu():
    """Exibe o menu de opções para o usuário."""
    print("\n===== CALCULADORA =====")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("5 - Sair")


def obter_numero(mensagem):
    """Solicita um número ao usuário, validando a entrada."""
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número válido.")


def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "5":
            print("Encerrando a calculadora. Até logo!")
            break

        if opcao not in ("1", "2", "3", "4"):
            print("Opção inválida. Tente novamente.")
            continue

        num1 = obter_numero("Digite o primeiro número: ")
        num2 = obter_numero("Digite o segundo número: ")

        if opcao == "1":
            resultado = somar(num1, num2)
            operador = "+"
        elif opcao == "2":
            resultado = subtrair(num1, num2)
            operador = "-"
        elif opcao == "3":
            resultado = multiplicar(num1, num2)
            operador = "*"
        else:
            resultado = dividir(num1, num2)
            operador = "/"

        print(f"\nResultado: {num1} {operador} {num2} = {resultado}")


if __name__ == "__main__":
    main()
