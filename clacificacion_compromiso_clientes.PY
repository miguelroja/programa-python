# Matriz vacía para almacenar las sesiones
sesiones = []

# Función para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Ingreso de los 6 registros por parte del usuario
print("==== INGRESO DE DATOS DE LAS 6 SESIONES ====")
for i in range(6):
    print(f"\nSesión número {i + 1}")
    id_cliente = int(input("Ingrese el ID del cliente: "))
    duracion = int(input("Ingrese la duración de la sesión en segundos: "))
    clics = int(input("Ingrese el número de clics realizados: "))
    
    # Agregamos la fila a la matriz
    sesiones.append([id_cliente, duracion, clics])

# Generación del informe final
print("\n\n===== INFORME NIVEL DE COMPROMISO DE CLIENTES =====")
for registro in sesiones:
    idc = registro[0]
    dur = registro[1]
    clic = registro[2]
    resultado = clasificar_compromiso(dur, clic)
    print(f"ID Cliente: {idc} | Duración: {dur}s | Clics: {clic} | Nivel Compromiso: {resultado}")
