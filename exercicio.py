# #1 - Leia uma matriz 4 x 4, conte e escreva quantos vaores maioresque 10 ela possui.

linha = int(input("Digite a quantidade " "linhas da matriz \n"))
coluna = int(input("Digite a qunatidade de" "colunas da matriz \n"))

matriz = [int] * linha
for l in range(len(matriz)):
    matriz[l] = [int] * coluna
tam = linha * coluna 
valores = [int] * tam
cont = 0 
# ler linhas 
for l in range(len(matriz)):
    #ler colunhas 
    for c in range(len(matriz[l])):
        matriz[l][c] = int(input("Digite o valor \n"))
        if matriz[l][c] >10:
            valores[cont] = matriz[l][c]
            cont = cont +1

for l in range(len(matriz)):
    print(matriz[l])

print(cont)

#2 - Declare uma matriz 5 x 5. Preencha com 1 a diagonal principal e com 0 os demais elementos Escreva ao final a matriz obtida.

linha = int(input("Digite a quantidade " "linhas da matriz \n"))
coluna = int(input("Digite a qunatidade de" "colunas da matriz \n"))

matriz = [int] * linha
for l in range(len(matriz)):
    matriz[l] = [int] * coluna
tam = linha * coluna 
valores = [int] * tam
cont = 0 
# ler linhas 
for l in range(len(matriz)):
    #ler colunhas 
    for c in range(len(matriz[l])):
        if l == c:
            matriz[l][c] = 1
        else:
            matriz[l][c] = 0

for l in range(len(matriz)):
    print(matriz[l])

#3 - Faça um programa que preenche uma matriz 4 x 4 com o produto do valor da linha e da coluna de cada elemento. Em seguida, imprima na tela a matriz.

linha = int(input("Digite a quantidade " "linhas da matriz \n"))
coluna = int(input("Digite a qunatidade de" "colunas da matriz \n"))

matriz = [int] * linha
for l in range(len(matriz)):
    matriz[l] = [int] * coluna
tam = linha * coluna 
valores = [int] * tam
# ler linhas 
for l in range(len(matriz)):
    #ler colunhas 
    for c in range(len(matriz[l])):
        matriz[l][c] = l * c

for l in range(len(matriz)):
    print(matriz[l])

# 4 - Leia uma matriz 4 x 4, imprima a matriz e retorne a localização (linha e a coluna) do maior valor.
from random import randint
linha = int(input("Digite a quantidade " "linhas da matriz \n"))
coluna = int(input("Digite a qunatidade de" "colunas da matriz \n"))

matriz = [int] * linha
for l in range(len(matriz)):
     matriz[l] = [int] * coluna
     tam = linha * coluna 
     valores = [int] * tam
maiorvalor = 0 
pos_1 = 0
pos_2 = 0
#ler linhas 
for l in range(len(matriz)):
    #ler colunhas 
    for c in range(len(matriz[l])):
        matriz[l][c] = randint(1,100) #int(input("Digite o valor \n"))
        if matriz[l][c] >= maiorvalor:
            maiorvalor = matriz[l][c]
            pos_1 = l
            pos_2 = c 
       
for l in range(len(matriz)):
    print(matriz[l])

print(maiorvalor)
print(pos_1, pos_2)

# 5 - Leia uma matriz 5 x 5. Leia também um valor X. O programa deverá fazer uma busca desse valor na matriz e, ao final, escrever a localização (linha e coluna) ou uma mensagem de “não encontrado”.

from random import randint
linha = int(input("Digite a quantidade " "linhas da matriz \n"))
coluna = int(input("Digite a qunatidade de" "colunas da matriz \n"))

matriz = [int] * linha
for l in range(len(matriz)):
    matriz[l] = [int] * coluna
tam = linha * coluna 
valores = [int] * tam
maiorvalor = 0 
valorChave = 0
pos_1 = [0]
pos_2 = [0]
# ler linhas 
for l in range(len(matriz)):
    #ler colunhas 
    for c in range(len(matriz[l])):
        matriz[l][c] = randint(1,100) #int(input("Digite o valor \n"))
        valorChave = int(input("Digite um valor de 1 a 100: "))

# mostra a matriz 
for l in range(len(matriz)):
    print(matriz[l])

# busca do valorChave na matriz
encontrado = False
for l in range(len(matriz)):
    for c in range(len(matriz[l])):
        if matriz[l][c] == valorChave:
            encontrado = True
            pos_1 = l
            pos_2 = c

if encontrado:
    print(f"\nValor {valorChave} encontrado na posição linha={pos_1}, coluna={pos_2}")
else:
    print("\nValor não encontrado")


# 6 - Leia duas matrizes 4 x 4 e escreva uma terceira com os maiores valores de cada posição das matrizes lidas.

from random import randint
linha = int(input("Digite a quantidade " "linhas da matriz \n"))
coluna = int(input("Digite a qunatidade de" "colunas da matriz \n"))

# Primeira matriz
matriz1 = [int] * linha
for l in range(len(matriz1)):
    matriz1[l] = [int] * coluna
tam = linha * coluna 
valores = [int] * tam
# ler linhas da primeira matriz
for l in range(len(matriz1)):
    #ler colunhas 
    for c in range(len(matriz1[l])):
        matriz1[l][c] = randint(1,100) 

# mostra a primeira matriz 
print("Primeira matriz:")
for l in range(len(matriz1)):
    print(matriz1[l])

# Segunda matriz
matriz2 = [int] * linha
for l in range(len(matriz2)):
    matriz2[l] = [int] * coluna
# ler linhas da segunda matriz
for l in range(len(matriz2)):
    #ler colunhas 
    for c in range(len(matriz2[l])):
        matriz2[l][c] = randint(1,100) 

# mostra a segunda matriz 
print("Segunda matriz:")
for l in range(len(matriz2)):
    print(matriz2[l])

# Terceira matriz com os maiores valores
matriz3 = [int] * linha
for l in range(len(matriz3)):
    matriz3[l] = [int] * coluna
# calcular os maiores valores
for l in range(len(matriz3)):
    for c in range(len(matriz3[l])):
        matriz3[l][c] = max(matriz1[l][c], matriz2[l][c])

# mostra a terceira matriz 
print("Terceira matriz (maiores valores):")
for l in range(len(matriz3)):
    print(matriz3[l])