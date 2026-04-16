import os

os.system('clear')

def calculadora_lambda():
    primeiro_numero = float(input('Digite o primeiro número: '))
    segundo_numero = float(input('Digite o segundo número: '))
    operacao = input('| + | - | * | / | Escolha a operação: ')
    operadores = {
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: a / b if b != 0 else "Erro: Divisão por zero" 
    }

    if operacao in operadores:
        resultado = operadores[operacao]
    else:
        os.system('clear')
        print(f'Operação "{operacao}" é inválida! Tente novamente.')
        calculadora_lambda()

    print()
    print(f'O resultado da operação {primeiro_numero} {operacao} {segundo_numero} é: {resultado(primeiro_numero,segundo_numero)}')

calculadora_lambda()