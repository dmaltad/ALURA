#Funções simples
from cairo import SVG_UNIT_CM


def somar(a, b):
    soma = a + b
    return soma

#Função com parâmetros padrão
def cumprimentar(nome = "Visitante"):
    print(f"Olá, {nome}!")

cumprimentar() # Saída: Olá, Visitante!
cumprimentar("Jade") # Saída: Olá, Jade!

#Funções Built-in
'''
print()	Exibe valores no console.
input()	Lê uma entrada do usuário como string.

type()	Retorna o tipo de um objeto.
isinstance()	Verifica se um objeto pertence a um tipo específico ou a uma tupla de tipos. Retorna True se for do tipo indicado, caso contrário, retorna False.
len()	Retorna o tamanho de uma string, lista ou tupla.

str()	Converte um valor para string.
int()	Converte um valor para inteiro.
float()	Converte um valor para decimal.
bool()	Converte um valor para True ou False.
list()	Converte um iterável para lista.
dict()	Cria um dicionário.
set()	Cria um conjunto.

abs()	Retorna o valor absoluto de um número.
round()	Arredonda um número.
max()	Retorna o maior valor entre os fornecidos.
min()	Retorna o menor valor entre os fornecidos.
sum()	Retorna a soma de uma lista de números.

filter(operação, iterável)	Filtra elementos de um iterável com base em uma condição.
map(função, iterável)	Aplica uma função a cada elemento de um iterável.
zip(iterável, iterável2, …)	Une dois ou mais iteráveis, criando pares de elementos correspondentes.
sorted(iterável, key=função, reverse=bool)	Retorna uma nova lista ordenada a partir de um iterável. Pode receber um argumento key para personalizar a ordenação.
reversed(iterável)	Retorna um iterador com os elementos de um iterável na ordem inversa.
'''

#Funções recursivas
def fatorial(n):
    if n == 0:
        return 1
    return n * fatorial(n - 1)

print(fatorial(5)) # Saída: 120

#Funções anônimas (lambda)
# Sintaxe
# lambda argumentos: expressão
soma = lambda a, b: a + b
print(soma(3, 5)) # Saída: 8

#Funções dentro de funções (closure)
def multiplicador(n): # Função externa
    def multiplica(x): # Closure
        return x * n
    return multiplica # Retorna a função interna

triplo = multiplicador(3)
valor = triplo(5)
print(valor) # Saída: 15

def criar_saudacao(saudacao):
    def saudar(nome):
        return f"{saudacao}, {nome}!"
    return saudar

bom_dia = criar_saudacao("Bom dia")
boa_noite = criar_saudacao("Boa noite")
print(bom_dia("Vini")) # Saída: Bom dia, Vini!
print(boa_noite("Ana")) # Saída: Boa noite, Ana!

