class ListaVacioException(Exception):
    def __init__(self, message):
        super().__init__(message)

def calcularPromedio(numeros: list) -> int:
    if len(numeros) == 0:
        raise ListaVacioException("No puedes iterar una lista vacía.")
    else:
        promedio = sum(numeros) / len(numeros) # con sum (que es un iterador) sumamos cada elemento, y con len obtenemos la longitud del array.
        return promedio # devolvemos el promedio (valor int)
    
try:
    promedio = calcularPromedio([])
    print("Promedio:", promedio)
except ListaVacioException as e:
    print(e)