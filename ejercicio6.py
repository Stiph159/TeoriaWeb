import math

num_raiz = float(input("Numero para raiz cuadrada: "))
num_abs = float(input("Numero para valor absoluto: "))
num_exp = float(input("Numero para e elevado a n: "))

raiz = math.sqrt(num_raiz)
absoluto = abs(num_abs)
exponencial = math.exp(num_exp)

print("Raiz cuadrada:", format(raiz, ".2f"))
print("Valor absoluto:", format(absoluto, ".2f"))
print("e elevado:", format(exponencial, ".2f"))
