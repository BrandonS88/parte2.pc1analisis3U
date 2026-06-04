# diccionario bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)


clientes = {}
opcion = ''
while opcion != '6':
    if opcion == '1':
        nit = input('Introduce NIT del cliente: ')
        nombre = input('Introduce el nombre del cliente: ')
        direccion = input('Introduce la direccion del cliente: ')
        telefono = input('Introduce el telefono del cliente: ')
        email = input('Introduce el correo electronico del cliente: ')
        vip = input('¿Es un cliente preferente (5/N)? ')
        cliente = {'nombre':nombre, 'direccion':direccion, 'telefono':telefono, 'email':email, 'preferente':vip == 'S' }
        clientes[nit] - cliente
    if opcion == '2':
        nit = input('Introduce NIF del cliente: ')
        if nit in clientes:
            del clientes[nit]
        else:
            print('No existe el cliente con el nif', nit)
    if opcion == '3':
        nit = input ('Introduce NIF del cliente: ')
        if nit in clientes:
            print("NIT:", nit)
            for clave, valor in clientes[nit].items():
                print(clave.title() + ':', valor)
        else:
            print('No existe el cliente con el nit', nit)
    if opcion == '4':
        print('Lista de clientes')
        for clave, valor in clientes.items():
            print(clave, valor['nombre' ])
    if opcion == '5':
        print('Lista de clientes preferentes')
        for clave, valor in clientes.items():
            if valor['preferente' ]:
                print(clave, valor['nombre' ])
    opcion = input('Menu de opciones\n(1) Anadir cliente\n(2) Eliminar cliente\ncliente\n(3) Mostrar cliente\n(4) Listar clientes\n(5) Listar clientes preferentes\n(6) Terminar\nElige una opcion:')