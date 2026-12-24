# 1. Crea una tupla con los valores (10, 20, 30, 40, 50) e imprímela.

tup_one = (10, 20, 30, 40, 50)
print(tup_one)



# 2. Accede al segundo elemento de la tupla (100, 200, 300, 400, 500) y muéstralo.

tuple_two = (100, 200, 300, 400, 500)
print(tuple_two[1])


# 3. Intenta modificar el primer elemento de la tupla (1, 2, 3) a 10 y observa el resultado.

tuple_three : tuple = (1, 2, 3) 

try:
    #tuple_three[0] = 10
    print('Comentado por que dará error')
except:
    print('Dará un error')



# 4. Cuenta cuántas veces aparece el número 3 en la tupla (1, 2, 3, 3, 4, 5, 3).

tuple_four = (1, 2, 3, 3, 4, 5, 3)
print(tuple_four.count(3))


# 5. Encuentra el índice de la primera aparición de la cadena "Python" en la tupla ("Java", "Python", "JavaScript", "Python").

tuple_five = ("Java", "Python", "JavaScript", "Python")
print(tuple_five.index('Python'))



# 6. Concatena dos tuplas: (1, 2, 3) y (4, 5, 6) e imprime la tupla resultante.

result_tuple = (1, 2, 3) + (4, 5, 6)
print(result_tuple)


# 7. Crea una subtupla con los elementos desde la posición 2 hasta la 4 (sin incluir la 4) de la tupla (10, 20, 30, 40, 50).

tuple_six = (10, 20, 30, 40, 50)
tuple_mini = tuple_six[2:4]
print(tuple_mini)


# 8. Convierte la tupla ("rojo", "verde", "azul") en una lista, cambia el segundo elemento a "amarillo" y vuelve a convertirla en una tupla. Imprime la tupla resultante.

tuple_seven = ("rojo", "verde", "azul")
tup_to_list : list = list(tuple_seven)
tup_to_list[1] = 'Amarillo'
tuple_seven = tuple(tup_to_list)
print(tuple_seven)



# 9. Elimina una tupla llamada my_tuple usando del y luego intenta imprimirla para ver el resultado.


my_tuple = (60,)
print(my_tuple)

#del my_tuple  #Dará error pq no existe
try:
    print(my_tuple)
except:
    print('ya no existe')

# 10. Crea una tupla con un solo elemento (el número 100) e imprímela. Asegúrate de usar la sintaxis correcta para crear una tupla con un solo elemento.

unique_tuple = (100,)
print(type(unique_tuple))