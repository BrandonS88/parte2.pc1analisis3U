# diccionario bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)


nombre = input ("como te llamas? ")
edad = input("cuantos años tienes? ")
direccion = input("cual es tu direccion? ")
telefono = input("cual es tu mumero de telefono? ")
persona = {'nombre': nombre, 'edad': edad, 'direccion': direccion, 'telefono': telefono}
print(persona['nombre'], 'tiene', persona ['edad'], "años, vive en", persona['direccion'], "y su mumero de telefono es", persona['telefono'])