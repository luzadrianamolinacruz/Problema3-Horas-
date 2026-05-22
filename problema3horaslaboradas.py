def evaluar_jornada_recurso(registro_recurso, umbral_horas=40):
    """
    Calcula la suma total de horas semanales y clasifica la jornada.
    """
    nombre = registro_recurso[0]
    horas_diarias = registro_recurso[1:]
    
    # Lógica de negocio: Sumar horas semanales
    total_horas = sum(horas_diarias)
    
    # Clasificación de la jornada
    if total_horas > umbral_horas:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
        
    return nombre, total_horas, clasificacion

def ejecutar_control_horas():
    # 1. Matriz con 4 recursos y sus horas trabajadas por día (5 días)
    # Formato: [Nombre, Lun, Mar, Mie, Jue, Vie]
    matriz_recursos = [
        ["Adriana Molina", 8, 8, 9, 8, 8],      # Total: 41 (Sobretiempo)
        ["Alejandra Vivas", 8, 7, 8, 8, 6],     # Total: 37 (Horario Estándar)
        ["Rafael Molina", 10, 9, 9, 8, 8],     # Total: 44 (Sobretiempo)
        ["Adelia Cruz", 8, 8, 8, 8, 8]         # Total: 40 (Horario Estándar)
    ]
    
    print("--- REPORTE SEMANARAL DE JORNADAS LABORALES ---")
    print(f"{'Nombre del Recurso':<20} | {'Horas Totales':<13} | {'Clasificación':<15}")
    print("-" * 55)
    
    # 2. Procesar la matriz y mostrar la salida
    for registro in matriz_recursos:
        nombre, total_horas, clasificacion = evaluar_jornada_recurso(registro)
        print(f"{nombre:<20} | {total_horas:<13} | {clasificacion:<15}")

if __name__ == "__main__":
    ejecutar_control_horas()