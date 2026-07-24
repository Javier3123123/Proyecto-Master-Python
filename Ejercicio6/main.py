numero = 26

def calcularFactorial(numero: int):
    numerosFactorial = []
    while numero != 1:
        for i in range(2,14):
            if numero % i == 0:
                numerosFactorial.append(i)
                numero = numero / i
                break
    return numerosFactorial
        
print(calcularFactorial(numero))