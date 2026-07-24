class EdadSuperiorException(Exception):
    def __init__(self, message):
        super().__init__(message)

try:
    edad = int(input("Edad? -> "))
    if edad < 0 or edad > 120:
        raise EdadSuperiorException("La edad no está en el rango (0-120).")
    print("Edad:", edad)
except ValueError:
    print("Escribe un valor numérico.")
except EdadSuperiorException as e:
    print(e)