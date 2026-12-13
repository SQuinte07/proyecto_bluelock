import pandas as pd
import matplotlib.pyplot as plt
import requests

lista_jugadores = []

def registrar_jugador():
    print("Registrar Jugador")
    nombre = input("Ingrese el nombre del jugador: ")
    equipo = input("Ingrese el equipo del jugador: ")

    jugador = {
        "nombre": nombre,
        "equipo": equipo,
        "goles": []
    }

    lista_jugadores.append(jugador)
    print("jugador registrado con exito.")

def registrar_goles():
        print("Registrar goles en un partido")
        if len(lista_jugadores) == 0:
            print("Aun no hay jugadores registrados.")
            return

        nombre_buscar = input("Escriba el nombre del jugador: ")
        encontrado = False

        for jugador in lista_jugadores:
            if jugador["nombre"].lower() == nombre_buscar.lower():
                goles_partido = int(input("Cuantos goles anoto en el partido?: "))
                jugador["goles"].append(goles_partido)
                print("Goles agregados correctamente.")
                encontrado = True
                break

        if encontrado == False:
                print("No se encontro jugador con ese nombre.")

def ver_promedio_y_tabla():
     print("Estadisticas y promedio de goles")
     if len(lista_jugadores) == 0:
         print("No hay datos para mostrar.")
         return

     datos_tabla = []

     for jugador in lista_jugadores:
          lista_goles = jugador["goles"]
          if len(lista_goles) > 0:
               suma = sum(lista_goles)
               promedio = suma / len(lista_goles)
          else: 
               suma = 0
               promedio = 0.0

          print(f"Jugador: {jugador['nombre']}, Equipo: {jugador['equipo']}, total goles: {suma}, Promedio: {round(promedio, 2)}")

          datos_tabla.append({
            "jugador": jugador["nombre"],
            "equipo": jugador["equipo"],
            "total_goles": suma,
            "promedio": round(promedio, 2)
        })

     df = pd.DataFrame(datos_tabla)
     print("Resumen en forma de tabla:")
     print(df)

def aprueba_rendimineto():
     print("Verificar si un jugador aprueba el rendimiento")
     if len(lista_jugadores) == 0:
         print("No hay jugadores registrados.")
         return

     for jugador in lista_jugadores:
          lista_goles = jugador["goles"]
          if len(lista_goles) > 0:
               promedio = sum(lista_goles) / len(lista_goles)
          else:
               promedio = 0

          if promedio >= 0.5:
            estado = "Aprueba rendimiento goleador"
          else:
            estado = "No aprueba rendimiento goleador"
          print(f"Jugador: {jugador['nombre']}, Promedio de goles: {round(promedio, 2)}, Estado: {estado}")

opcion = ""

while opcion != "5":
    print("\nMenu de opciones:")
    print("1. Registrar jugador")
    print("2. Registrar goles en un partido")
    print("3. Ver promedio y tabla de goles")
    print("4. Verificar si un jugador aprueba el rendimiento")
    print("5. Salir")

    opcion = input("Seleccione una opción (1-5): ")

    if opcion == "1":
        registrar_jugador()
    elif opcion == "2":
        registrar_goles()
    elif opcion == "3":
        ver_promedio_y_tabla()
    elif opcion == "4":
        aprueba_rendimineto()
    elif opcion == "5":
        print("Saliendo del programa...")
    else:
        print("Opción inválida. Por favor, seleccione una opción válida.")