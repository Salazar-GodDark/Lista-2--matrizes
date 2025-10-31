matriz = []

for i in range (3):
    linha = []
    
    for i in range (3):
        num = int(input("Digite uns numeros: ")) 
        linha.append(num)
    matriz.append(linha)
 
for linha in matriz:
     print(linha)
     soma = 0 
for linha in matriz: 
 for elemento in linha: 
  soma += elemento 
print('Soma:', soma) 
