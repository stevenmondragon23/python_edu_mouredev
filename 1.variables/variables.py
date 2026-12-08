'''
#Variables

La convención es: 
1. Minusculas
2. Snake case
3. No usar palabras reservadas
4. No usar números o carácteres especiales


Ejemplo: 
'''
my_variable = 'Este sí es una buena práctica'
firstname = 'Este también'
my_age = 21
boolean_value = False

#! MALA PRACTICA
#? ASIGNACIÓN DE VARIABLE EN LINEA

name, age = 'Steven',10 #Se asignan respectivamente
print(name,age)


#! Imprimir los valores

print(my_variable, firstname, my_age, boolean_value, type(boolean_value))



#? CAMBIOS DE TIPO

#! A STR

num_value = 10
var_to_str = str(num_value) # Se ha generado un cambio de tipo. 

# Como se puede ver, se ha generado un cambio de tipo a str
print("Variable: ", num_value, " Nuevo tipo: ", type(var_to_str))


#! A INT

try_int = '10'
try_str = 'hola'

print(int(try_int), type(int(try_int))) 
#Console: 10 tipo int

#print(int(try_str)) #Dará error


##* Len Method - Saber la cantidad de caracteres componen un string 

password = 'a12abc'
password_long = len(password)
print(password_long)

new_password = '12bcca'
print(len(new_password))

num = 1020210201
#print(len(num)) #!-> dará error, len es solo para strings

two_words = 'Sal y sal'
print(len(two_words)) #? Los espacios cuentan como caracteres

##* INPUTS 

name = input('Cuál es tu nombre? ') #-Pausa la ejeución para recolectar cierto dato para almacenarlo en la variable. 
print(f"Nombre: {name}.\nLongitud: {len(name)}.")


##? COMENTARIOS DE TIPOS

pet_name: str  = 'Lux' #Es un comentario que deja un comentario de tipo para ayudarnos cuando volvamos a revisar el código