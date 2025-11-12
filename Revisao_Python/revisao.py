#  # print -> imprime algo na tela
# print("bom dia!")

# nome = "Pietro"
# inteiro = 16
# dinheiro = 4.50

# booleana = True # ou False - falso

# print(booleana)

#  # ler alguma informacao - input
# nome = input("informe um nome:")

#  #Bibliotecas - Importar um conjunto de codigo pronto
#  #import os


# # Funções - trecho  de codigo que pode ser reutilizado

# # def NOME():
# def boa_vindas():
#     print("Seja bem vindo!")
#     print("Esta é a minha função!")

# boa_vindas()
# boa_vindas()
# boa_vindas()
# boa_vindas()
# boa_vindas()
    
#  # Uma função pode receber informações (parametros/argumentos)
#  # Dar boas vindas com o nome da pessoa
# def Boas_vindas(algum_nome, algum_sobrenome):
#     print("seja bem vindo,", algum_nome, algum_sobrenome)

# sobrenome = input ("Informe seu sobrenome: ")

# Boas_vindas("pietro", "Santana")
# Boas_vindas(nome, sobrenome)

# #funcao que recebe 2 numeros e mostra a soma deles

# def soma (a, b):
#     resultado=a+ b
#     print("A soma é:", resultado)
# soma (3,10)

# #subtracao, dvisao, e multiplicacao

# def divisao (a, b):
#     resultado=a/ b 
#     print ("A divisao dos dois numeros é:", resultado)
# divisao (4,2)


# def subtracao(algum_numero, algume_outro_numero):
#     print ("O resultado da subtração desses numeros é: ",algum_numero - algume_outro_numero)

# subtracao(10, 5)


# def multiplicação(algum_numero, algume_outro_numero):
#     print ("O resultado da multiplicação desses numeros é: ",algum_numero * algume_outro_numero)

# multiplicação(4, 4)

# Tratamento de erro
# try/except
# Tentar 
try:
    numero1 = int(input("informe o numero1: "))
    numero2 = int(input("informe o numero2: "))
except ValueError as e:
    print("Deu Ruim!", e)


# Exception - Exceções
    
# Métodos Principal
def main():
    print("principal")
    
#Permite que o codigo seja executado
#SEMPRE NO FINALDO CÓDIGO
if __name__ == '__main__':
    main()

