# 1. Imprime "¡Hola Mundo!" por consola.
print('¡Hola Mundo!')


# 2. Escribe un comentario de una sola línea explicando qué hace el código del Ejercicio 1.

#Print imprime en consola el mensaje que se coloque


# 3. Imprime tu nombre y edad en la misma línea utilizando la función print.

print('Steven Aarón - 21 años')

# 4. Usa la función type() para imprimir el tipo de dato de una cadena de texto, un número entero y un número decimal.

print(type("Cadena de texto"))
print(type(10))
print(type(2.4))



# 5. Escribe un comentario en varias líneas explicando qué son los tipos de datos en Python.

'''
¿Qué son los tipos de datos?
Es la categoría de un valor que define que información representa y que operaciones (métodos) se pueden aplicar con él. 

Categorías:

1. Texto: string
2. Numéricos: int, float, complex
3. Secuencias: list, tuple, range
4. Mapeo: dictionary
5. Conjuntos: set, frozenset
6. Booleano: bool
7. Binarios: bytes, bytearray, memoryview
8. Nulo: NoneType
'''



# 6. Imprime el resultado de concatenar dos cadenas de texto, por ejemplo: "Hola" y "Mundo".

c1 = 'Hola'
c2 = 'Mundo'

concat = c1 + " " + c2

print(concat)


# 7. Crea una variable para almacenar tu nombre, otra para tu edad, e imprime ambas en la misma línea.

nombre = 'Aarón'
edad = 21

print(f'{nombre} - {edad}')

# 8. Escribe un programa que solicite al usuario su nombre y lo imprima junto con un saludo.

name = input('Hola, dame tu nombre, por favor: ')
print(f'Hola! {name}, un placer conocerte')


# 9. Usa print() para mostrar el resultado de la suma de dos números enteros y el tipo de dato resultante.

n1 = 19
n2 = 10

suma = int(n1 + n2)

print(f'Resultado: {suma}, tipo: {type(suma)}')



# 10. Comenta el código del Ejercicio 9, y explica qué hace cada línea usando comentarios de una sola línea.

'''
n1 = 19
n2 = 10

suma = int(n1 + n2)

print(f'Resultado: {suma}, tipo: {type(suma)}')
'''

# n1 = 19 y n2 =10: crear variables y almacenan valores ahí

#suma = int(n1+n2): crea una variable que almacena la suma de ambas variables, el int es para cambiar el tipo en el proceso por si el caso (no es necesario en este caso)

#print(f'....'): imprime el valor de la variable "suma" y su tipo correspondiente