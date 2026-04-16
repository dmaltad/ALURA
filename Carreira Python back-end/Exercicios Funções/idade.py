import os
idade = None

def calcular_idade():
    os.system('clear')
    ano_nascimento = int(input('Digite o ano de nascimento: '))
    ano_atual = int(input('Digite o ano atual: '))
    idade = ano_atual - ano_nascimento
    print(f"A idade é {idade} anos." if idade > 1 else f"A idade é {idade} ano.")

calcular_idade()
