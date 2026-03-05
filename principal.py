import os
from saludo import saludar
from despedida import despedirse
from trabajando import trabajo

def limpiar():
    os.system("cls")   

def menu ():
    while True:
        print("1. saludar")
        print("2. despedir")
        print("3. Trabajar")
        print("4. Salir\n")
        print("")

        opcion=int(input("digite la opción: "))
        match opcion:
            case 1:
                limpiar()
                saludar()
                input("presione enter para continuar")
            case 2:
                limpiar()
                despedirse()
                input("presione enter para continuar")
            case 3:
                limpiar()
                trabajo()
                input("presione enter para continuar")    
            case 4:
                limpiar()
                print("saliendo del programa...")
                input("presione enter para continuar")
                break
            case _:
                print("Opción no válida, por favor intente de nuevo")
                limpiar()


if __name__ == "__main__":
    menu()            
    print("Programa finalizado")

