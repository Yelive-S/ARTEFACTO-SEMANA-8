"""
Mini sistema de produccion rural
Semana 8 - Ejercicios practicos de logica y resolucion de problemas

Este programa permite registrar la produccion de leche, maiz, tomates, limones y pollo
durante varios dias. Luego calcula totales, promedios y genera alertas si la produccion
promedio es baja.

El codigo esta escrito de manera sencilla para que los estudiantes puedan leerlo,
ejecutarlo, comprenderlo y mejorarlo.
"""


def pedir_numero_positivo(mensaje):
    """
    Pide un numero al usuario y valida que no sea negativo.

    Parametro:
        mensaje: texto que se muestra al usuario.

    Retorna:
        Un numero decimal mayor o igual a cero.
    """
    while True:
        try:
            valor = float(input(mensaje))
            if valor < 0:
                print("Error: el valor no puede ser negativo. Intente de nuevo.")
            else:
                return valor
        except ValueError:
            print("Error: debe ingresar un numero valido. Intente de nuevo.")


def registrar_produccion(dias):
    """
    Registra la produccion de leche, maiz, tomates, limones y pollo
    durante una cantidad de dias.

    Parametro:
        dias: numero de dias que se van a registrar.

    Retorna:
        total_leche, total_maiz, total_tomates, total_limones, total_pollo.
    """
    total_leche = 0
    total_maiz = 0
    total_tomates = 0
    total_limones = 0
    total_pollo = 0

    for dia in range(1, dias + 1):
        print("\nDia", dia)
        leche = pedir_numero_positivo("Ingrese litros de leche producidos: ")
        maiz = pedir_numero_positivo("Ingrese kilos de maiz cosechados: ")
        tomates = pedir_numero_positivo("Ingrese kilos de tomates cosechados: ")
        limones = pedir_numero_positivo("Ingrese kilos de limones cosechados: ")
        pollo = pedir_numero_positivo("Ingrese kilos de pollo producidos: ")

        total_leche = total_leche + leche
        total_maiz = total_maiz + maiz
        total_tomates = total_tomates + tomates
        total_limones = total_limones + limones
        total_pollo = total_pollo + pollo

    return total_leche, total_maiz, total_tomates, total_limones, total_pollo


def mostrar_reporte(dias, total_leche, total_maiz, total_tomates, total_limones, total_pollo):
    """
    Calcula promedios y muestra el reporte final.
    Tambien genera alertas si los promedios son bajos.
    """
    promedio_leche = total_leche / dias
    promedio_maiz = total_maiz / dias
    promedio_tomates = total_tomates / dias
    promedio_limones = total_limones / dias
    promedio_pollo = total_pollo / dias

    print("\n==============================")
    print("REPORTE FINAL DE PRODUCCION")
    print("==============================")
    print("Dias registrados:", dias)
    print("Total de leche:", total_leche, "litros")
    print("Promedio diario de leche:", promedio_leche, "litros")
    print("Total de maiz:", total_maiz, "kilos")
    print("Promedio diario de maiz:", promedio_maiz, "kilos")
    print("Total de tomates:", total_tomates, "kilos")
    print("Promedio diario de tomates:", promedio_tomates, "kilos")
    print("Total de limones:", total_limones, "kilos")
    print("Promedio diario de limones:", promedio_limones, "kilos")
    print("Total de pollo:", total_pollo, "kilos")
    print("Promedio diario de pollo:", promedio_pollo, "kilos")

    print("\nAlertas:")
    if promedio_leche < 8:
        print("- Alerta: la produccion promedio de leche es baja.")
    else:
        print("- La produccion promedio de leche es adecuada.")

    if promedio_maiz < 20:
        print("- Alerta: la produccion promedio de maiz es baja.")
    else:
        print("- La produccion promedio de maiz es adecuada.")

    if promedio_tomates < 5:
        print("- Alerta: la produccion promedio de tomates es baja.")
    else:
        print("- La produccion promedio de tomates es adecuada.")

    if promedio_limones < 5:
        print("- Alerta: la produccion promedio de limones es baja.")
    else:
        print("- La produccion promedio de limones es adecuada.")

    if promedio_pollo < 5:
        print("- Alerta: la produccion promedio de pollo es baja.")
    else:
        print("- La produccion promedio de pollo es adecuada.")


def main():
    """
    Funcion principal del programa.
    Organiza el flujo completo de ejecucion.
    """
    print("MINI SISTEMA DE PRODUCCION RURAL")
    print("Este programa registra leche, maiz, tomates, limones y pollo durante varios dias.")

    dias = int(pedir_numero_positivo("\nIngrese la cantidad de dias a registrar: "))

    if dias == 0:
        print("No se puede calcular produccion con cero dias.")
        return

    total_leche, total_maiz, total_tomates, total_limones, total_pollo = registrar_produccion(dias)
    mostrar_reporte(dias, total_leche, total_maiz, total_tomates, total_limones, total_pollo)


if __name__ == "__main__":
    main()
