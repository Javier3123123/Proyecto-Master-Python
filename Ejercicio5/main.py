numeros = [1,5,6,8,5,6,9,1,2] # suspenso
nota_aprobado = 5

def mediaAprobado(numeros: list):
    media = 0
    for numero in numeros:
        media += numero # vamos sumando la media poco a poco iterando en el array.
    
    media = media / len(numeros) # calculamos media y sobreescribimos la variable media con el resultado.
    
    if media >= nota_aprobado:
        return True
    else:
        return False
    
print("Aprobado" if mediaAprobado(numeros) else "Suspenso")