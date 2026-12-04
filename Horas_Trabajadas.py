# ==========================================================
# FASE 5 - EVALUACIÓN FINAL POA
# Problema #5: Registro de Horas Trabajadas
# Estudiante: Maria Camila Vera Rico
# Grupo: 213022
# Fecha: Diciembre de 2026
# ==========================================================

# ---------------------- DATOS: Matriz de Horas ----------------------
# Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_recursos = [
    ["Carlos Pérez", 8, 9, 7, 8, 8],
    ["Ana Gómez", 9, 9, 8, 8, 7],
    ["Luis Torres", 6, 7, 7, 8, 6],
    ["Marta Ruiz", 9, 8, 9, 9, 8]
]

UMBRAL_HORAS = 40  # Umbral definido por la empresa

# ---------------------- FUNCIÓN: Calcular Total Horas ----------------------
def calcular_total_horas(horas_dias):
    """
    Propósito: Sumar las horas trabajadas durante los 5 días de la semana.
    
    Parámetros:
        horas_dias (list): Lista con las horas de cada día (Lunes a Viernes)
        
    Retorno:
        int: Suma total de horas semanales
    """
    total = sum(horas_dias)
    return total

# ---------------------- FUNCIÓN: Clasificar Jornada ----------------------
def clasificar_jornada(total_horas):
    """
    Propósito: Determinar si hay sobretiempo o es horario estándar.
    
    Parámetros:
        total_horas (int): Cantidad total de horas trabajadas en la semana
        
    Retorno:
        str: "Sobretiempo" si > 40, "Horario estándar" si ≤ 40
    """
    if total_horas > UMBRAL_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"

# ---------------------- FUNCIÓN: Generar Informe ----------------------
def generar_informe(matriz):
    """
    Propósito: Procesar cada recurso y mostrar el informe completo.
    """
    print("=" * 60)
    print("          📊 INFORME DE HORAS SEMANALES TRABAJADAS")
    print("=" * 60)
    print(f"{'Recurso':<18} {'Total Horas':<12} {'Clasificación':<20}")
    print("-" * 60)
    
    for fila in matriz:
        nombre = fila[0]
        horas = fila[1:]  # Desde la posición 1 hasta el final
        
        total = calcular_total_horas(horas)
        clasificacion = clasificar_jornada(total)
        
        print(f"{nombre:<18} {total:<12} {clasificacion:<20}")
    
    print("=" * 60)
    print(f"✅ Umbral de referencia: {UMBRAL_HORAS} horas/semana")
    print("=" * 60)

# ---------------------- EJECUCIÓN PRINCIPAL ----------------------
if __name__ == "__main__":
    generar_informe(matriz_recursos)