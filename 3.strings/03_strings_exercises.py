# 1. Declara una variable text con la frase “Aprendiendo Python” y luego imprime la longitud de la cadena usando len().

text = 'Aprendiendo Python'
print(len(text))


# 2. Concatena dos cadenas: “Hola” y “Python”, y muestra el resultado en una sola línea.

tx_p = 'Hola '
tx_s = 'Python'

print(tx_p + tx_s)


# 3. Crea una cadena que incluya un salto de línea, y luego imprímela para ver el resultado.

tx_con_salto = 'Yo\nsalto'
print(tx_con_salto)

# 4. Usa el formateo de cadenas con f-strings para imprimir tu nombre, apellido y edad en una cadena de texto.

nombre = 'Steven'
apellido = 'Mondragon'
edad = 21

print(f'Mi nombre es {nombre} {apellido} y tengo {edad} años')



# 5. Desempaqueta los caracteres de la palabra “Python” en variables separadas y luego imprímelos uno por uno.

a, b, c, d ,e, f  = 'Python'
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)


# 6. Extrae un “slice” de la palabra “Programación” para obtener los caracteres desde la posición 3 hasta la 7.

c = 'Programación'
print(f'{c[3:7]}')


# 7. Invierte la cadena “Python” usando slicing y muestra el resultado.

p = 'Python'
p_inver = p[::-1]
print(p_inver)


# 8. Convierte la cadena “aprendiendo python” en mayúsculas usando el método adecuado e imprímela.

t = 'aprendiendo python'
t_may = t.upper()
print(t_may)


# 9. Cuenta cuántas veces aparece la letra “n” en la cadena “Programación en Python”.

r = 'Programación en Python'
print(r.count('n'))




# 10. Verifica si la cadena “12345” es numérica usando el método adecuado e imprime el resultado.

n = '12345'
print(n.isnumeric())


print('Hola Python'[0:4])