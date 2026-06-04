# diccionario bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)


facturas = {}
cobrado = 0
pendiente = 0
more = ''
while more != 'T':
    if more == 'A':
        clase = input('introduce el numero de las facturas: ')
        coste = float(input('introduce el coste de la factura: '))
        facturas[clave] = coste
        pendiente += coste
    if more == 'P':
        clave = input('introduce el numero de la factura a pagar: ')
        coste = facturas.pop(clave, 0)
        cobrado += coste 
        pendiente -= coste
        print('recaudado:', cobrado)
        print('pendiente de cobro: ', pendiente)
        more = input('quieres añadir una nueva factura (A), apagarla (P) o terminar (T)? ')

