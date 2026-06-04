# diccionario bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)


frutas = {'Platano':1.35, 'Manzana':0.8, 'Pera':0.85, 'Naranja':0.7}
fruta = input('que fruta quieres? ').title()
kg = float(input('¿Cuántos kilos?'))
if fruta in frutas:
    print(kg, 'kilos de', fruta, 'valen Q.', frutas[fruta]*kg)
else:
    print("Lo siento, la fruta", fruta, "no esta disponible.")