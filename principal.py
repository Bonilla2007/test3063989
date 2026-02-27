import os

def limpiar():
    os.system("cls")   

def menu ():
    while True:
        print("1. saludar")
        print("2. despedir")
        print("3. Salir\n")
        print("")

        opcion=int(input("digite la opción: "))
        match opcion:
            case 1:
                limpiar()
                print("Hola, bienvenid@ a la mejor clase")
                input("presione enter para continuar")
            case 2:
                limpiar()
                print("Adios, hasta la próxima clase")
                input("presione enter para continuar")
            case 3:
                limpiar()
                print("saliendo del programa...")
                input("presione enter para continuar")
                break
            case _:
                print("Opción no válida, por favor intente de nuevo")
                limpiar()

menu()            
print("Programa finalizado")