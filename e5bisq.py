# diccionario bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)


curso = {'matematicas': 6, 'fisica': 4, 'quimica': 5}
total_creditos = 0
for asignatira, creditos in curso.items():
    print(asignatira, 'tiene', creditos, 'creditos')
    total_creditos += creditos 
    print('numero total de creditos del curso: ', total_creditos) 