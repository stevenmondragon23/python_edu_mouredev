# 1. Crea una lista con los números del 1 al 5 e imprímela.

list_one_to_five = [1,2,3,4,5]

# 2. Accede e imprime el tercer elemento de la lista [10, 20, 30, 40, 50].

one_list = [10, 20, 30, 40, 50]
print(one_list[2])


# 3. Agrega el número 6 al final de la lista [1, 2, 3, 4, 5] e imprímela.

two_list = [1, 2, 3, 4, 5]
two_list.append(6)
print(two_list)



# 4. Inserta el número 15 en la posición 2 de la lista [10, 20, 30, 40, 50].

three_list = [10, 20, 30, 40, 50]
three_list.insert(1,15)
print(three_list)


# 5. Elimina el primer valor 30 de la lista [10, 20, 30, 30, 40, 50].

four_list = [10, 20, 30, 30, 40, 50]
four_list.remove(30)
print(four_list)



# 6. Usa la función pop() para eliminar el último elemento de la lista [1, 2, 3, 4, 5] y almacénalo en una variable. Imprime la variable y la lista.

five_list = [1, 2, 3, 4, 5]
last_element = five_list.pop()
print(last_element)
print(five_list)


# 7. Invierte la lista [100, 200, 300, 400, 500] e imprímela.

normal_list = [100, 200, 300, 400, 500]
normal_list.reverse()
print(normal_list)


# 8. Ordena la lista [3, 1, 4, 2, 5] en orden ascendente e imprímela.

six_list = [3, 1, 4, 2, 5]

## ascendente ##
six_list.sort()
print(six_list)

## descendente ##
six_list.sort(reverse=True)
print(six_list)


# 9. Concatena las listas [1, 2, 3] y [4, 5, 6] y almacena el resultado en una nueva lista. Imprime la lista resultante.

seven_list = [1, 2, 3]

eight_list = [4, 5, 6]

concat_list = seven_list + eight_list
print(concat_list)


# 10. Crea una sublista con los elementos de la lista [10, 20, 30, 40, 50] que van desde la posición 1 hasta la 3 (sin incluir la posición 3).

nine_list = [10, 20, 30, 40, 50]
sli_list = nine_list[1:3]
sli_list.clear()
print(sli_list)
