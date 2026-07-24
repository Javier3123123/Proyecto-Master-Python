listaPalabras = ["Hola Mundo", "Test", "Mundo"]

def getStringCoincidente(array, coincidencia):
    palabrasCoincidentes = []
    for letra in array:
        if coincidencia in letra:
            palabrasCoincidentes.append(letra)
    return palabrasCoincidentes

print(getStringCoincidente(listaPalabras, "Hola"))