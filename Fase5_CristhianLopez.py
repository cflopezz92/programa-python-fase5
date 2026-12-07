# Nombre: Cristhian Fabriani Lopez MUñoz
# Grupo: 213022_591
# Programa: Ingenieria en Inteligencia Artificial y Ciencia de Datos
# Código Fuente: autoría propia  

# Matriz: [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]
HORAS_EQUIPO = [
    ["Paola", 8, 8, 8, 8, 8],       # Suma: 40
    ["Cristian", 9, 9, 9, 9, 6],    # Suma: 42
    ["Elkin", 7, 7, 7, 7, 7],       # Suma: 35
    ["Felipe", 10, 10, 10, 10, 5],  # Suma: 45
]

# Función de procesamiento
def procesar_jornadas(matriz_recursos):
    # Encabezado del informe
    print("=========================================================================")
    print("                  INFORME DE HORAS SEMANALES DEL EQUIPO                  ")
    print("=========================================================================")

    # Encabezados de la tabla
    print(f"{'Nº':<5} | {'RECURSO':<15} | {'TOTAL HORAS':<12} | {'CLASIFICACION'}")
    print("-" * 56)

    # Recorremos cada fila, cada recurso de la matriz
    # Usamos enumerate para obtener el numero de fila (start=1)
    for indice, recurso in enumerate(matriz_recursos, start=1):
        nombre = recurso[0] # El nombre está en la posición 0

        # Sumar las horas que están de la posición 1 a la 5.
        total_horas = 0
        for i in range(1, len(recurso)): # recorre los índices 1, 2, 3, 4, 5
            total_horas = total_horas + recurso[i]

        # Clasificar la jornada con un if/else
        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else: 
            clasificacion = "Horario estándar"

        # Mostrar el resultado  alineado como una tabla
        print(f"{indice:<5} | {nombre:<15} | {total_horas:<12} | Clasificacion: {clasificacion}")              
    print("=========================================================================")   

# Bloque de ejecucion principal
if __name__ == "__main__":
    procesar_jornadas(HORAS_EQUIPO)


