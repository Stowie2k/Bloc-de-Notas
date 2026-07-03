import os, pyfiglet
from colorama import Style, Fore

notas = []

while True:
    os.system('cls')
    print(Fore.CYAN + pyfiglet.figlet_format("Bloc de Notas - PY", font="doom")) 
    
    for i, nota in enumerate(notas):
        print(f"[{i + 1}] {nota}")

    print(Fore.GREEN+ f"\n1.Agregar Nota"+ Style.RESET_ALL +"|" + Fore.RED+"2.Eliminar Nota"+Style.RESET_ALL+"|"+Fore.YELLOW+"3.Salir"+Style.RESET_ALL)

    opcion = int(input(f"\nSeleccione una opción: "))

    if opcion == 1:
        nota = input("Nota: ")
        notas.append(nota)
    if opcion == 2:
        borrar = int(input("Número de nota a eliminar: "))
        notas.pop(borrar - 1)
    if opcion == 3:
        print("Saliendo del Bloc de Notas...")
        break