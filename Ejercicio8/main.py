try:
    primerNumero = int(input("Primemr número? -> "))
    segundoNumero = int(input("Segundo número? -> "))
    print("La división fue correcta. Resultado:", primerNumero / segundoNumero)
except ZeroDivisionError:
    print("No puedes dividir entre 0.")
except ValueError:
    print("Escribe un valor numérico.")