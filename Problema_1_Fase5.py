# Problema 1 - Fase 5 - Evaluacion Final POA
# Evaluacion del nivel de compromiso de sesiones de clientes

# 1. Matriz con los datos iniciales: [ID, Duracion, Clics]
sesiones = [
    ["C001", 240, 12],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 200, 4],
    ["C005", 30, 10]
]

# 2. Funcion que calcula la clasificacion de compromiso
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# 3. Programa principal: recorre la matriz y muestra el informe
print("Informe de compromiso de sesiones")
print("--------------------------------")

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"Cliente {id_cliente}: {clasificacion}")