# 1. Crea un diccionario con las claves name, age, y country, asignando valores a cada una. Imprime el diccionario.


my_dict = {"name": "Steven", "age": 21, "country": "Perú"}

# 2. Accede al valor de la clave name en el diccionario.

print(my_dict["name"])


# 3. Añade una nueva clave job con el valor "Programador" al diccionario del punto anterior. Imprime el diccionario actualizado.

my_dict["Programador"] = True
print(my_dict)

# 4. Modifica el valor de la clave age en el diccionario para que sea 38. Imprime el diccionario actualizado.

my_dict["age"] = 38
print(my_dict)


# 5. Elimina la clave country del diccionario e imprime el diccionario resultante.

del my_dict["country"]
print(my_dict)

# 6. Crea un diccionario donde las claves sean números del 1 al 5 y los valores sean sus cuadrados (ejemplo: 1: 1, 2: 4, ...).

square_dict = dict()

for i in range(1, 6):
    square_dict[i] = i**2

print(square_dict)


# 7. Verifica si la clave age está presente en el diccionario {"name": "Brais", "age": 37, "country": "Galicia"}.


dict_two = {"name": "Brais", "age": 37, "country": "Galicia"}


# 8. Imprime solo las claves del diccionario.

print(dict_two.keys())


# 9. Convierte las claves del diccionario en una lista e imprime la lista resultante.

key_two = list(dict_two.keys())
print(key_two)


# 10. Crea un nuevo diccionario a partir de una lista de claves ["name", "age", "job"] usando fromkeys(), asignando a todas las claves el valor "Desconocido".


key_list = ["name", "age", "job"]

new_dict = dict.fromkeys((key_list), "Desconocido")
print(new_dict)
