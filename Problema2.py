"""
Programa: Gestión de Ventas "Cine Full"
Autor: JHORMAN STEVEN BERMÚDEZ RAMIREZ
Curso: Fundamentos de Programación
Grupo: 213022
Descripción: Registra ventas mensuales, calcula el acumulado y determina bonificaciones.
"""

# Configuración de datos iniciales
VENTAS_POR_MES = {"enero": 1200, "febrero": 1500, "marzo": 800, "abril": 2100}
LIMITE_BONO = 5000

def agregar_ventas(diccionario, mes, monto):
    """
    Agrega o actualiza el monto de ventas de un mes específico.
    """
    if monto < 0:
        print("Error: El monto no puede ser negativo.")
        return list(diccionario.values())
    
    diccionario[mes] = monto
    return list(diccionario.values())

def calcular_total_ventas(lista_ventas):
    """
    Suma todos los valores de la lista de ventas.
    """
    return sum(lista_ventas)

# --- Bloque Principal de Ejecución ---
if __name__ == "__main__":
    intentos = 0
    # Se ajusta a 1 ciclo para demostración rápida según la guía
    while intentos < 1:
        mes_nuevo = "mayo"
        try:
            venta_input = input(f"Ingrese las ventas para el mes de {mes_nuevo}: ")
            venta = float(venta_input)
            
            # Procesamiento de datos
            valores_actualizados = agregar_ventas(VENTAS_POR_MES, mes_nuevo, venta)
            total_acumulado = calcular_total_ventas(valores_actualizados)

            print(f"\n--- Reporte de Ventas ---")
            print(f"Total acumulado: ${total_acumulado}")

            # Lógica de Bonificación
            if total_acumulado > LIMITE_BONO:
                print("ESTADO: ¡Felicidades! Se ha alcanzado el bono de desempeño.")
            else:
                faltante = LIMITE_BONO - total_acumulado
                print(f"ESTADO: Meta no alcanzada. Faltan ${faltante} para el bono.")
            
            intentos += 1  # Evita el bucle infinito
            
        except ValueError:
            print("ERROR: Por favor ingrese un número válido para las ventas.")
