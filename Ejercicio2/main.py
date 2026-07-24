numeros = [1,2,3,4,5,6]

# definimos lambda para optimizar código y usamos map
def doblarNumeros(array):
    return list(map(lambda x: x * 2, array))

#print(doblarNumeros(numeros))