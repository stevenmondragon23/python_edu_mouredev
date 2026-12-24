# 1. Crea un set con los números del 1 al 5 e imprímelo.

set_one = {1,2,3,4,5}
print(set_one)

# 2. Añade el número 6 al set {1, 2, 3, 4, 5} e imprímelo.

set_one.add(6)
print(set_one)

# 3. Intenta añadir el número 5 al set {1, 2, 3, 4, 5} nuevamente. ¿Qué sucede?

set_one.add(5) #* No se podrá, ya que Set no admite repetidos


# 4. Verifica si el número 3 está en el set {1, 2, 3, 4, 5} e imprime el resultado.

print(3 in set_one)


# 5. Elimina el número 4 del set {1, 2, 3, 4, 5} e imprime el set resultante.

set_one.remove(4)
print(set_one)


# 6. Usa el método clear() para vaciar un set y luego imprime su longitud.

set_one.clear()
print(set_one)



# 7. Convierte el set {"manzana", "naranja", "plátano"} en una lista e imprime el primer elemento de la lista.

set_one = {"manzana", "naranja", "plátano"}
set_to_list = list(set_one)
print(set_to_list[0])


# 8. Realiza la unión de dos sets: {1, 2, 3} y {4, 5, 6}, e imprime el set resultante.

set_two = {1, 2, 3}
set_three = {4, 5, 6}
set_union = set_two.union(set_three)
print(set_union)


# 9. Calcula la diferencia entre los sets {1, 2, 3, 4} y {3, 4, 5, 6} e imprime el resultado.

set_four = {1, 2, 3, 4}
set_five = {3, 4, 5, 6}


diffenrece_four_to_five = set_four.difference(set_five) #!Aquello que está en 4 y no en 5
diffenrece_five_to_four = set_five.difference(set_four) #! Aquello que está en 5 y no en 4
print(diffenrece_five_to_four.union(diffenrece_four_to_five)) #! La unión de ambos

##? Solución rápida (Diferencia simetrica)


fast_difference = set_four.symmetric_difference(set_five)
print(fast_difference)

# 10. Elimina un set llamado my_set usando del y luego intenta imprimirlo para ver el resultado.
my_set  = set()



del my_set
##print(my_set) # Dará error