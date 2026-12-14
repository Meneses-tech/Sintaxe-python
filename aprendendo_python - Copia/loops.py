# contador = 10
# while contador >= 1:
#     print(f"contagem atual: {contador}")
#     contador-= 1 

# senha = "joao123"
# tentativa_senha = ""
# while senha != tentativa_senha:
#     tentativa_senha = input("digite sua senha: ")
#     if tentativa_senha != senha:
#         print("senha errada, tente novamente")
#     else:
#      print("voce acertou!")

# compras=["arroz", "feijão", "abobora", "leite"]
# for item in compras:
#     print(f"voce precisa compprar: {item}")

numeros = [5, 6, 2, 9, 0, 8, 2, 1, 5, 6]
for numero in numeros:
    if numero % 2 == 0:
        # break
        continue
    print(numero)
    
    
