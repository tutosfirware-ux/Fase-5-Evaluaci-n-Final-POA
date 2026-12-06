"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 4: Videoteca digital

Descripción:
    Una videoteca digital guarda su catálogo en una matriz con el formato
    [Título, Año de lanzamiento, Calificación (1 a 10), Género].
    El programa cuenta cuántos títulos cumplen, de forma simultánea,
    un criterio de popularidad (calificación mayor o igual a un umbral) y
    un criterio de actualidad (año de lanzamiento mayor o igual a un año límite).
"""


# ---------------------------------------------------------------------------
# MÓDULOS (FUNCIONES)
# ---------------------------------------------------------------------------
def contar_titulos(catalogo, umbral_calificacion, anio_limite):
    """Cuenta los títulos que cumplen AMBOS criterios al mismo tiempo.

    Parámetros:
        catalogo             -- matriz [Título, Año, Calificación, Género]
        umbral_calificacion  -- calificación mínima aceptada (>=)
        anio_limite          -- año de lanzamiento mínimo aceptado (>=)
    Retorna:
        cantidad (int) de títulos que cumplen las dos condiciones.
    """
    contador = 0
    for titulo in catalogo:
        anio = titulo[1]
        calificacion = titulo[2]
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
    return contador


def mostrar_catalogo(catalogo):
    """Imprime el catálogo completo en forma de tabla."""
    print(f"{'Título':<16}{'Año':<8}{'Calif.':<9}{'Género'}")
    print("-" * 50)
    for titulo in catalogo:
        print(f"{titulo[0]:<16}{titulo[1]:<8}{titulo[2]:<9}{titulo[3]}")
    print("-" * 50)


def leer_numero(mensaje, minimo, maximo):
    """Pide un número por teclado y repite la pregunta hasta que esté
    dentro del rango [minimo, maximo]."""
    while True:
        try:
            valor = float(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            print(f"  Valor fuera de rango. Ingrese un número entre {minimo} y {maximo}.")
        except ValueError:
            print("  Entrada no válida. Ingrese un número.")


# ---------------------------------------------------------------------------
# DATOS INICIALES: matriz con 8 títulos
# Formato: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
# ---------------------------------------------------------------------------
catalogo = [
    ["Inception",    2010, 8.8, "Ciencia ficción"],
    ["Parasite",     2019, 8.5, "Thriller"],
    ["Coco",         2017, 8.4, "Animación"],
    ["Joker",        2019, 8.4, "Drama"],
    ["Avatar",       2009, 7.9, "Ciencia ficción"],
    ["Cars 2",       2011, 6.1, "Animación"],
    ["Oppenheimer",  2023, 8.3, "Drama"],
    ["The Matrix",   1999, 8.7, "Ciencia ficción"],
]

# Criterios definidos por defecto
UMBRAL_CALIFICACION = 8.0
ANIO_LIMITE = 2015

# ---------------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------------
print("=== VIDEOTECA DIGITAL: TÍTULOS POPULARES Y ACTUALES ===\n")
mostrar_catalogo(catalogo)

umbral = UMBRAL_CALIFICACION
anio_min = ANIO_LIMITE
continuar = "s"

while continuar == "s":
    total = contar_titulos(catalogo, umbral, anio_min)
    print(f"\nCriterios -> Calificación >= {umbral} y Año >= {int(anio_min)}")
    print(f"Total de títulos que cumplen ambos criterios: {total}")

    continuar = input("\n¿Desea probar otros criterios? (s/n): ").strip().lower()
    if continuar == "s":
        umbral = leer_numero("Nueva calificación mínima (1 a 10): ", 1, 10)
        anio_min = leer_numero("Nuevo año límite (1900 a 2030): ", 1900, 2030)

print("\nFin del programa.")
