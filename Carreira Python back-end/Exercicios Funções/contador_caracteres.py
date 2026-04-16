import os

def contar_caracteres():
    os.system('clear')
    palavra = input('Digite uma palavra: ')
    caracteres = len(palavra)
    print(f'A palavra tem {caracteres} caracteres.' if caracteres > 1 else f'A palavra tem {caracteres} caracter.' )

contar_caracteres()