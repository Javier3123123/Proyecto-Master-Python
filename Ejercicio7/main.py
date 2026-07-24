tupla = ("Lista", "De", "Strings")

def tuplaToList(tupla: tuple):
    return list(map(str, tupla))

print(tuplaToList(tupla))