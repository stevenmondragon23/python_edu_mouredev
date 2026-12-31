# 1. Escribe un programa que verifique si un número es positivo, negativo o cero.

number_example = 10

if number_example == 0:
    print('El número es 0')
elif number_example < 0:
    print('El número es negativo')
else:
    print('El número es positivo')


# 2. Solicita al usuario que ingrese su edad y muestra un mensaje indicando si es mayor de edad(18 años o más) o menor de edad.

user_age = int(input('Cuál es su edad?\n'))

if user_age < 18: 
    print('Eres menor de edad')
else: 
    print('Eres mayor de edad')



# 3. Escribe un programa que verifique si una cadena de texto está vacía y muestre un mensaje en consecuencia.

user_string = ''

if user_string:
    print('No está vacía')
else:
    print('Está vacía')


# 4. Crea un programa que solicite dos números al usuario y compare cuál es mayor. Si son iguales, muestra un mensaje indicando la igualdad.

n_a = int(input('Deme el primer número: '))
n_b = int(input('\bDeme el segundo número: '))

if n_a > n_b:
    print('El primer número es mayor')
elif n_b > n_a:
    print('El segundo número es mayor')
else: 
    print('Son iguales')


# 5. Escribe un programa que verifique si un número es divisible por 3 y por 5 al mismo tiempo.

num_divisible = 12

if num_divisible % 3 == 0 and num_divisible % 5 == 0:
    print('Es divisible entre 3 y 5')
else: 
    print('No es divisible entre 3 y 5 al mismo tiempo')



# 6. Solicita al usuario que ingrese un número y verifica si es par o impar.

u_num = int(input('Deme un número: '))

if u_num % 2 == 0:
    print('Es par')
else: 
    print('Es impar')




# 7. Escribe un programa que determine si una persona puede votar en función de su edad(mayor o igual a 18). Si tiene 16 o 17 años, indica que puede votar con permiso especial.


votar_permiso = [16, 17]
edad_votar = 18

edad_votante = int(input('Dime tu edad: '))

if edad_votante in votar_permiso: 
    print('Necesitas un permiso especial')
elif edad_votante >= 18: 
    print('Tienes edad para votar')
else: 
    print('No tienes edad para votar')

# 8. Crea un programa que solicite una contraseña al usuario y verifique si coincide con una contraseña predefinida. Si no coincide, muestra un mensaje de error.

program_password = '123aa'

user_password = input('Confirme la contraseña: ')

if user_password == program_password:
    print('Validación completa')
else: 
    print('Contraseña no coincide')


# 9. Escribe un programa que determine si un número está entre 10 y 20 (ambos incluidos).

rango = range(10,21)
num_range = 15

if num_range in rango: 
    print('Se encuentra en el rango')
else: 
    print('No se encuentra en el rango')


# 10. Escribe un programa que simule un semáforo: solicita al usuario que ingrese un color(rojo, amarillo, verde) y muestra un mensaje indicando si debe detenerse, estar alerta o avanzar.


semaforo_luz = input('Indicame que luz tiene el semaforo: ')
respuesta_formateada = semaforo_luz.lower().replace(' ','')


if respuesta_formateada == 'verde':
    print('Avanza')
elif respuesta_formateada == 'rojo':
    print('Detente')
else: 
    print('Alerta!!')
