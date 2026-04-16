import os

os.system('clear')

def definir_desconto():
    porcentagem = float(input("Digite a porcentagem de desconto: "))
    valor = float(input("Digite o valor da compra: ")) 
    def calcular_desconto(valor):
        return valor - (valor * (porcentagem/100))
    
    return calcular_desconto(valor)

print(definir_desconto())
