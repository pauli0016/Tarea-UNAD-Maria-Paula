# ==============================================================================
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Problema 5 
# ==============================================================================

# funcion para clasificar la jornada laboral segun el Umbral
def clasificar_jornada(horas_totales):
    UMBRAL_HORAS = 40
    if horas_totales > UMBRAL_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"

#funcion principal para registrar y analizar la jornada laboral de los empleados
def registrar_y_analizar_jornada():
    print("==================================================")
    print("      SISTEMA DINÁMICO DE CONTROL DE HORAS        ")
    print("==================================================")
    
    #Matriz vacia donde almacenaremos los datos finales
    matriz_horas_semanales = []
    
    #Lista de los días de la semana para solicitar las horas trabajadas
    dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    
    #Contador para llevar el número de trabajadores registrados
    contador_trabajadores = 0
    
    #Bucle para registrar múltiples empleados hasta que el usuario decida detenerse
    while True:
        print("--------------------------------------------------")
        respuesta = input("¿Desea registrar un empleado? (si/no): ").strip().lower()
        print("--------------------------------------------------")
        
        #opción para salir del bucle si el usuario no desea registrar más empleados
        if respuesta in ["no", "n"]:
            break
        #opción para registrar un nuevo empleado si el usuario responde afirmativamente
        elif respuesta in ["si", "s"]:
            
            contador_trabajadores += 1
            print(f"\n--- Registrando al Trabajador #{contador_trabajadores} ---")
            
            #Solicitar el nombre del empleado 
            nombre = input("Nombre del Empleado: ").strip()
            
            #Por si el usuario ingresa un nombre vacio
            if nombre == "":
                print("El nombre no puede estar vacío. Por favor, ingrese un nombre válido.") 
                contador_trabajadores -= 1
                continue
            
            #Variable para acumular las horas trabajadas por el empleado
            total_horas_trabajador = 0
            
            #Bucle para solicitar las horas trabajadas en cada día de la semana
            for dia in dias_semana:
                while True:
                    try:
                        horas = float(input(f"Horas trabajadas el {dia}: "))
                        if horas >= 0:
                            total_horas_trabajador += horas
                            break
                        else:
                            print("Las horas no pueden ser negativas. Por favor, ingrese un valor válido.")
                    except ValueError:
                        print("Entrada no válida. Por favor, ingrese un número.")
            
            #llamar a la función para clasificar la jornada laboral del empleado según el total de horas trabajadas
            clasificacion = clasificar_jornada(total_horas_trabajador)
            
            #Crear una fila con el nombre del empleado, total de horas trabajadas y su clasificación, y agregarla a la matriz de horas semanales
            fila_trabajador = [nombre, total_horas_trabajador, clasificacion]
            matriz_horas_semanales.append(fila_trabajador)
        else:
            print("Respuesta no válida. Por favor, responda con 'si' o 'no'.")
    
    #Una vez que se han registrado todos los empleados, se muestra un informe con el nombre de cada empleado, el total de horas trabajadas y su clasificación de jornada laboral
    if len(matriz_horas_semanales) > 0:
        print("\n==================================================")
        print("      INFORME DE CONTROL DE HORAS SEMANALES         ")
        print("==================================================")
        print(f"{'Nombre':<20} {'Horas Totales':<15} {'Clasificación':<20}")
        print("--------------------------------------------------")
        
        #Bucle para imprimir cada registro de la matriz de horas semanales con formato alineado
        for registro in matriz_horas_semanales:
            nom = registro[0]
            horas_totales = registro[1]
            jornada = registro[2]
            
            print(f"{nom:<20} {horas_totales:<15.2f} {jornada:<20}")
        
        print("==================================================")
    
    #Si no se registraron empleados, se muestra un mensaje indicando que no hay datos para mostrar
    else:
        print("No se registraron empleados. No hay datos para mostrar.")

if __name__ == "__main__":
    registrar_y_analizar_jornada()