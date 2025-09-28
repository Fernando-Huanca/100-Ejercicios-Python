#
# Escribe un programa que se encargue de comprobar si un número es o no primo.
# Hecho esto, imprime los números primos entre 1 y 100.
#

def esPrimo(n):
    cont = 0
    div = n//2
    valor = False
    while div != 0:
        if n%div == 0:
            cont = cont + 1
        div = div - 1
    if cont == 1:
        valor = True
    return valor


for i in range(0,101):
    if esPrimo(i):
        print(i, end=', ')