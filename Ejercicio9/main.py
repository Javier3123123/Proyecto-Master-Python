listaMascotasProhibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]

def excluirMascotas(mascotas: list):
    return list(filter(lambda mascota: mascota not in listaMascotasProhibidas, mascotas))

print(excluirMascotas(['Mapache', 'León', 'Avestruz', 'Cocodrilo']))