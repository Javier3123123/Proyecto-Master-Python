cadena_texto = "Hola, soy un texto"

def contar_letras(cadena):
    mapa = {}
    for letra in cadena:
        if letra not in mapa:
            mapa[letra] = 1
        else:
            mapa[letra]+=1
    return mapa

#print(contar_letras(cadena_texto))