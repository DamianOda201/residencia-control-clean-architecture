class Config:
    """
    Configuración del sistema.
    
    Centraliza los parámetros de configuración del prototipo.
    """
    
    # Configuración de simulación
    FRECUENCIA_MUESTREO_SEGUNDOS = 2
    NUMERO_RESIDENTES_SIMULADOS = 3
    DURACION_SIMULACION_SEGUNDOS = 30
    
    # Configuración de sensores
    PROBABILIDAD_ANOMALIA_PULSO = 0.2
    PROBABILIDAD_FIEBRE = 0.15
    PROBABILIDAD_CAIDA = 0.05
    
    # Configuración de notificación
    ARCHIVO_LOG = "alertas_residencia.log"
    
    # Residentes de prueba
    RESIDENTES_PRUEBA = [
        {"id": "RES-001", "nombre": "María González", "edad": 78, "habitacion": "101"},
        {"id": "RES-002", "nombre": "Carlos Rodríguez", "edad": 82, "habitacion": "102"},
        {"id": "RES-003", "nombre": "Ana Martínez", "edad": 75, "habitacion": "103"}
    ]