'''
Existen diversos tipos de operadores en Python:

1. Aritmeticos

2. Comparasión

3. Lógicos

4. Bit a Bit

5. Identidad

6. Pertenencia
'''


#! ==========================================
#! OPERADORES EN PYTHON
#! ==========================================

#? 1. OPERADORES ARITMÉTICOS
# Permiten realizar operaciones matemáticas.

a = 10
b = 3

print(a + b)   # Suma: 13
print(a - b)   # Resta: 7
print(a * b)   # Multiplicación: 30
print(a / b)   # División: 3.333...
print(a // b)  # División entera: 3
print(a % b)   # Módulo (resto): 1
print(a ** b)  # Potencia: 1000


#? 2. OPERADORES DE COMPARACIÓN
# Comparan dos valores y devuelven True o False.

print(a == b)  # Igual que: False
print(a != b)  # Diferente de: True
print(a > b)   # Mayor que: True
print(a < b)   # Menor que: False
print(a >= b)  # Mayor o igual que: True
print(a <= b)  # Menor o igual que: False


#? 3. OPERADORES LÓGICOS
# Permiten combinar o negar condiciones.

edad = 21
tiene_dni = True

print(edad >= 18 and tiene_dni)  # AND: True si ambas son True
print(edad < 18 or tiene_dni)    # OR: True si al menos una es True
print(not tiene_dni)             # NOT: Invierte el resultado



#? 4. OPERADORES BIT A BIT (BITWISE)
# Trabajan directamente con la representación binaria de los números.
# Comparan o modifican cada bit (0 o 1).

a = 5  # Binario: 0101
b = 3  # Binario: 0011

#* AND (&): Devuelve 1 si AMBOS bits son 1.
# 0101
# 0011
# ----
# 0001 = 1
print(a & b)  # 1


#* OR (|): Devuelve 1 si AL MENOS UNO de los bits es 1.
# 0101
# 0011
# ----
# 0111 = 7
print(a | b)  # 7


#* XOR (^): Devuelve 1 si los bits son DIFERENTES.
# 0101
# 0011
# ----
# 0110 = 6
print(a ^ b)  # 6


#* NOT (~): Invierte todos los bits (0 -> 1 y 1 -> 0).
# En Python trabaja con enteros de precisión arbitraria
# usando complemento a dos conceptual.
print(~a)  # -6


#* LEFT SHIFT (<<): Desplaza los bits hacia la izquierda.
# Los espacios de la derecha se rellenan con ceros.
# 0101 -> 1010
print(a << 1)  # 10


#* RIGHT SHIFT (>>): Desplaza los bits hacia la derecha.
# En enteros positivos, los espacios de la izquierda
# se rellenan con ceros.
# 0101 -> 0010
print(a >> 1)  # 2



#? 5. OPERADORES DE IDENTIDAD
# Comprueban si dos variables hacen referencia al mismo objeto.

lista1 = [1, 2, 3]
lista2 = lista1
lista3 = [1, 2, 3]

print(lista1 is lista2)      # Mismo objeto: True
print(lista1 is lista3)      # Mismo objeto: False
print(lista1 is not lista3)  # Distinto objeto: True


#? 6. OPERADORES DE PERTENENCIA
# Comprueban si un elemento existe dentro de una colección.

frutas = ["manzana", "pera", "uva"]

print("pera" in frutas)         # Pertenece: True
print("naranja" in frutas)      # Pertenece: False
print("naranja" not in frutas)  # No pertenece: True


# ==========================================
# OPERADORES CON STRINGS (str)
# ==========================================

# 1. OPERADORES ARITMÉTICOS
# Permiten concatenar (unir) y repetir cadenas de texto.

nombre = "Steven"

print(nombre + " Mondragon")  # Concatenación: une dos strings.
print(nombre * 3)             # Repetición: repite el string 3 veces.


# 2. OPERADORES DE COMPARACIÓN
# Comparan cadenas de texto y devuelven True o False.
# La comparación distingue entre mayúsculas y minúsculas.

print("Python" == "Python")  # Igualdad: True
print("Python" != "Java")    # Diferencia: True
print("abc" < "def")         # Orden lexicográfico: True


# 3. OPERADORES LÓGICOS
# Evalúan strings según si tienen contenido (truthy)
# o están vacíos (falsy).
# Devuelven uno de los operandos o un valor booleano con not.

print("Hola" and "Python")  # AND: devuelve el segundo string.
print("" or "Python")       # OR: devuelve el primer valor verdadero.
print(not "")               # NOT: invierte el valor lógico (True).


# 4. OPERADORES DE IDENTIDAD
# Comprueban si dos variables hacen referencia al mismo objeto,
# no simplemente si contienen el mismo texto.

a = "Hola"
b = a
c = "Hola"

print(a is b)  # True: ambas referencias apuntan al mismo objeto.
print(a is c)  # No se debe usar para comparar contenido.


# 5. OPERADORES DE PERTENENCIA
# Comprueban si un texto o carácter existe dentro de otro string.

texto = "Aprendiendo Python"

print("Python" in texto)       # True: el texto está presente.
print("Java" in texto)         # False: el texto no está presente.
print("Java" not in texto)     # True: el texto no está presente.


# 6. OPERADORES BIT A BIT
# No funcionan directamente con strings.
# Están diseñados para operar con valores enteros.

a = "Hola"
b = "Mundo"

# print(a & b)  # TypeError
# print(a | b)  # TypeError
# print(a ^ b)  # TypeError
