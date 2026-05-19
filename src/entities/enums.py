from enum import Enum


class TipoAlerta(Enum):
    """Tipos de alertas según el dominio de residencia de ancianos"""
    PULSO_ANOMALO = "PULSO_ANOMALO"
    TEMPERATURA_EXTREMA = "TEMPERATURA_EXTREMA"
    CAIDA_DETECTADA = "CAIDA_DETECTADA"
    AUSENCIA_MOVIMIENTO = "AUSENCIA_MOVIMIENTO"
    PUERTA_ABIERTA = "PUERTA_ABIERTA"


class NivelSeveridad(Enum):
    """Niveles de severidad para priorizar alertas"""
    BAJA = 1
    MEDIA = 2
    ALTA = 3
    CRITICA = 4


class TipoSensor(Enum):
    """Tipos de sensores disponibles en la residencia"""
    PULSO = "PULSO"
    TEMPERATURA_CORPORAL = "TEMPERATURA_CORPORAL"
    TEMPERATURA_AMBIENTAL = "TEMPERATURA_AMBIENTAL"
    CAIDA = "CAIDA"
    MOVIMIENTO = "MOVIMIENTO"
    PUERTA = "PUERTA"