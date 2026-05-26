# ==============================================================================
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Problema Seleccionado: Problema 4 - Videoteca Digital
# Estudiante: Esteban Mauricio Mesa Holguin
# Grupo: 213022B_2201
# ==============================================================================

def contar_titulos_populares_recientes(matriz_peliculas, umbral_calificacion, anio_limite):
    """
    Módulo (función) encargado de recorrer la matriz de la videoteca,
    evaluar los criterios solicitados mediante lógica de negocio estructurada
    y retornar el conteo total de títulos que cumplen.
    """
    contador = 0
    
    for pelicula in matriz_peliculas:
        anio = pelicula[1]
        calificacion = pelicula[2]
        
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
            
    return contador

def ejecutar_sistema_videoteca():
    """
    Función principal que controla el flujo de la aplicación.
    Inicializa los datos y coordina la interfaz de usuario.
    """
    print("==================================================")
    print("      SISTEMA DE AUDITORÍA - VIDEOTECA DIGITAL    ")
    print("==================================================\n")
    
    videoteca = [
        ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
        ["Avengers Endgame", 2019, 8.4, "Acción/Ciencia Ficción"],
        ["Toy Story 3", 2010, 8.3, "Animación/Aventura"],
        ["El paseo 3", 2013, 5.1, "Comedia"],
        ["Super Mario Bros La película", 2023, 7.0, "Animación/Aventura"],
        ["Una esposa de mentiras", 2011, 6.4, "Comedia/Romance"],
        ["Bad Boys", 1995, 6.8, "Acción/Comedia"],
        ["Duro de Matar", 1988, 8.2, "Acción/Suspenso"]
    ]
    
    umbral_calificacion = 8.0
    anio_limite = 2015
    
    print(
        f"Criterios de evaluación seleccionados:\n"
        f" - Calificación mínima requerida: {umbral_calificacion}\n"
        f" - Año de lanzamiento posterior o igual a: {anio_limite}\n"
    )
    
    total_cumplen = contar_titulos_populares_recientes(videoteca, umbral_calificacion, anio_limite)
    
    print("--------------------------------------------------")
    print(f"RESULTADO: {total_cumplen} títulos cumplen con ambos criterios simultáneamente.")
    print("==================================================")

if __name__ == "__main__":
    ejecutar_sistema_videoteca()