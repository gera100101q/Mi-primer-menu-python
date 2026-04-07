# --- PROGRAMA: ASISTENTE DE AVENTURA RPG ---

def mostrar_menu(heroe):
    print("\n==================================")
    print("     SISTEMA DE CONTROL RPG")
    print(f"     Heroe actual: {heroe}")
    print("==================================")
    print("1. Verificar estado del heroe")
    print("2. Consultar distancia al proximo dungeon")
    print("3. Cambiar nombre del heroe")
    print("4. Ver inventario")
    print("5. Calcular danio de ataque")
    print("6. Salir del juego")

def ejecutar_asistente():
    heroe = "Guerrero sin nombre"
    continuar = True

    print("==================================")
    print("  Bienvenido al Mundo de Eldoria  ")
    print("  Tu aventura comienza ahora...   ")
    print("==================================")

    while continuar:
        mostrar_menu(heroe)
        opcion = input("\nSeleccione una opcion (1-6): ")

        if opcion == "1":
            print("\nEstado del heroe:")
            print(f"   Nombre : {heroe}")
            print("   Vida   : 100/100")
            print("   Mana   : 80/80")
            print("   Nivel  : 1")

        elif opcion == "2":
            distancia = 15
            print(f"\nEl proximo dungeon esta a {distancia} km.")
            print("Preparate para la batalla!")

        elif opcion == "3":
            nuevo_nombre = input("\nIngresa el nombre de tu heroe: ")
            heroe = nuevo_nombre
            print(f"Nombre actualizado! Bienvenido, {heroe}!")

        elif opcion == "4":
            print("\nInventario:")
            print("   - Espada de hierro  (danio: 15)")
            print("   - Escudo de madera  (defensa: 10)")
            print("   - Pocion de vida x3")

        elif opcion == "5":
            print("\nCalculadora de danio de ataque")
            try:
                ataque = float(input("   Ingresa tu stat de Ataque: "))
                defensa = float(input("   Ingresa la Defensa del enemigo: "))
                multiplicador = float(input("   Multiplicador de habilidad (ej: 1.5 para golpe fuerte): "))

                dano_base = ataque * multiplicador
                dano_final = dano_base - defensa

                if dano_final < 0:
                    dano_final = 0

                print(f"\n   Danio base       : {dano_base:.1f}")
                print(f"   Defensa enemigo  : {defensa:.1f}")
                print(f"   DANIO FINAL      : {dano_final:.1f}")

                if dano_final == 0:
                    print("   El ataque no penetro la defensa.")
                elif dano_final >= 50:
                    print("   GOLPE CRITICO! Danio masivo!")
                else:
                    print("   Ataque exitoso!")

            except ValueError:
                print("   Por favor ingresa solo numeros.")

        elif opcion == "6":
            print(f"\nCerrando sesion del heroe {heroe}...")
            print("Hasta la proxima aventura!")
            continuar = False

        else:
            print("\nOpcion no valida. Intenta de nuevo.")

# Iniciar el programa
ejecutar_asistente()
