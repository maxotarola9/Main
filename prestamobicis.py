#prestamobicis

CAPACIDAD_MAXIMA = 20
bicis_disponibles = 20
total_movimientos = 0

ejecutando = True

while ejecutando:
    print("\n╔" + "═" * 49 + "╗")
    print("║          CONTROL DE PRÉSTAMOS - ECOBICI         ║")
    print("╠" + "═" * 49 + "╣")
    print("║  ► [1] Bicicletas disponibles                   ║")
    print("║  ► [2] Prestar bicicleta                        ║")
    print("║  ► [3] Devolver bicicleta                       ║")
    print("║  ► [4] Historial de préstamos                   ║")
    print("║  ► [5] Salir                                    ║")
    print("╚" + "═" * 49 + "╝")
    
    opcion = input(" Seleccione una opción » ") 

    if opcion == "1":
        print("\n╔" + "═" * 49 + "╗")
        print(f"║  Bicicletas actualmente disponibles: {bicis_disponibles}         ║")
        print("╚" + "═" * 49 + "╝")

    elif opcion == "2":
        if bicis_disponibles == 0:
            print("\n ║ ERROR ║ No hay bicicletas disponibles en este momento.")
            
            continue
            
        while True:
            try:
                print("\n╔" + "─" * 49 + "╗")
                print(f"   Disponibles para préstamo: {bicis_disponibles}")
                entrada_prestar = input("   ¿Cuántas bicicletas desea solicitar?: ")
                cantidad_prestar = int(entrada_prestar)
                
                if cantidad_prestar <= 0:
                    print("   ║ ERROR ║ La cantidad debe ser mayor a 0.")
                elif cantidad_prestar > bicis_disponibles:
                    print(f"   ║ ERROR ║ No puedes pedir más de las disponibles ({bicis_disponibles}).")
                else:
                    bicis_disponibles -= cantidad_prestar
                    total_movimientos += 1
                    print(f"\n   » ¡Préstamo aprobado de {cantidad_prestar} bicicleta(s)!")
                    print("╚" + "─" * 49 + "╝")
                    break
            except ValueError:
                print("   ║ ERROR ║ Debe ingresar un número entero válido.")

    elif opcion == "3":
        bicis_prestadas = CAPACIDAD_MAXIMA - bicis_disponibles
        if bicis_prestadas == 0:
            print("\n ║ ERROR ║ Todas las bicicletas están en la estación. No hay pendientes.")
            continue

        while True:
            try:
                print("\n╔" + "─" * 49 + "╗")
                print(f"   Bicicletas actualmente fuera: {bicis_prestadas}")
                entrada_devolver = input("   ¿Cuántas bicicletas desea devolver?: ")
                cantidad_devolver = int(entrada_devolver)
                
                if cantidad_devolver <= 0:
                    print("   ║ ERROR ║ La cantidad debe ser mayor a 0.")
                elif bicis_disponibles + cantidad_devolver > CAPACIDAD_MAXIMA:
                    print(f"   ║ ERROR ║ Operación inválida. Excede la capacidad máxima ({CAPACIDAD_MAXIMA}).")
                else:
                    bicis_disponibles += cantidad_devolver
                    total_movimientos += 1
                    print(f"\n   » ¡Devolución exitosa de {cantidad_devolver} bicicleta(s)!")
                    print("╚" + "─" * 49 + "╝")
                    break
            except ValueError:
                print("   ║ ERROR ║ Debe ingresar un número entero válido.")

    elif opcion == "4":
        bicis_prestadas = CAPACIDAD_MAXIMA - bicis_disponibles
        print("\n╔" + "═" * 49 + "╗")
        print("║              HISTORIAL DE LA SESIÓN             ║")
        print("╠" + "═" * 49 + "╣")
        print(f"  • Bicicletas actualmente prestadas: {bicis_prestadas}")
        print(f"  • Total de movimientos realizados:  {total_movimientos}")
        print("╚" + "═" * 49 + "╝")

    elif opcion == "5":
        print("\n╔" + "═" * 55 + "╗")
        print("║ Gracias por utilizar el sistema de préstamos. Hasta pronto. ║")
        print("╚" + "═" * 55 + "╝")
        ejecutando = False

    else:
        print("\n ║ ERROR ║ Opción inválida. Por favor seleccione del 1 al 5.")