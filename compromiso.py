"""Problema 1. Nivel de compromiso en una plataforma digital.

ANA ALENDRA PINZON QUEVEDO
"""

# Cada fila contiene [ID del cliente, duración en segundos, número de clics].
SESIONES = [
    ["U301", 240, 11],
    ["U302", 59, 12],
    ["U303", 210, 2],
    ["U304", 180, 9],
    ["U305", 181, 8],
    ["U306", 60, 3],
    ["U307", 181, 9],
]


def clasificar_compromiso(duracion_segundos, clics):
    """Devuelve el nivel de compromiso de una sesión."""
    if duracion_segundos > 180 and clics > 8:
        return "Alto"
    if duracion_segundos < 60 or clics < 3:
        return "Bajo"
    return "Medio"


def mostrar_informe(sesiones):
    """Imprime el ID del cliente y la clasificación de cada sesión."""
    print("Informe de compromiso de clientes")
    print(f"{'ID del cliente':<17} Nivel de compromiso")

    for id_cliente, duracion_segundos, clics in sesiones:
        nivel = clasificar_compromiso(duracion_segundos, clics)
        print(f"{id_cliente:<17} {nivel}")


if __name__ == "__main__":
    mostrar_informe(SESIONES)
