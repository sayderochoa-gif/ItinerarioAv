vuelos = {
    "AV101": ("Bogota", 5, 300),
    "AV202": ("Medellin", 3, 200),
    "AV303": ("Cartagena", 4, 250),
    "AV404": ("Cali", 2, 220)
}

reservas = []

print("Bienvenido a RiwiAirlines")

option = 'si'

while option == 'si': 
    nombre = input("Ingrese el nombre del pasajero: ")
    codigo_vuelo = input("Ingrese el código del vuelo: ").upper()
    if vuelos.get(codigo_vuelo):
        cantidad = int(input('Ingrese la cantidad de pasajeros: '))

        info_vuelo = vuelos[codigo_vuelo]
        disponibilidad = info_vuelo[1]
        if cantidad > disponibilidad:
            print('No hay reservas disponibles.')
        else:
            reservas.append((nombre, codigo_vuelo, disponibilidad))
            vuelos[codigo_vuelo] = (info_vuelo[0], disponibilidad - cantidad, info_vuelo[2])
    else: 
        print('El codigo ingresado no es valido.')

    option = input('Desea realizar otra reserva? (si/no):')
    print(reservas)
    print(vuelos)
