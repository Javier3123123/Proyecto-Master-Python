array1 = [1,2,3,4,5,6]
array2 = [4,5,6,7,8,9]

# vuelve a usar lambda function y se usa abs para detectar la diferencia entre los dos valores.
array_resultado = list(map(lambda v1, v2: abs(v1-v2), array1, array2))

#print(array_resultado)