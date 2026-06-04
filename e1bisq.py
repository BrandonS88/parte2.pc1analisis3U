# diccionario bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)


monedas = {'euro': '€', 'dollar':'$', 'yen':'¥'}
moneda = input("introduce una divisa: ")
print(monedas.get(moneda.title(), "la divisa no está."))
