from datetime import datetime
from typing import Optional
from entities.enums import TipoSensor


class SensorLectura:
    """
    Entidad de dominio que representa una lectura de sensor.
    
    Atributos:
        sensor_id (str): Identificador del sensor
        residente_id (str): Identificador del residente asociado (puede ser None)
        tipo (TipoSensor): Tipo de sensor
        valor (float): Valor leído del sensor
        timestamp (datetime): Fecha y hora de la lectura
        unidad (str): Unidad de medida (bpm, °C, boolean, etc.)
    """
    
    def __init__(self, sensor_id: str, tipo: TipoSensor, valor: float,
                 residente_id: Optional[str] = None, 
                 timestamp: Optional[datetime] = None,
                 unidad: str = ""):
        self.sensor_id = sensor_id
        self.residente_id = residente_id
        self.tipo = tipo
        self.valor = valor
        self.timestamp = timestamp or datetime.now()
        self.unidad = unidad
    
    def es_valor_normal(self) -> bool:
        """Verifica si el valor está dentro de rangos normales básicos"""
        if self.tipo == TipoSensor.PULSO:
            return 50 <= self.valor <= 120
        elif self.tipo == TipoSensor.TEMPERATURA_CORPORAL:
            return 35.0 <= self.valor <= 38.0
        elif self.tipo == TipoSensor.CAIDA:
            return self.valor == False
        return True
    
    def __str__(self) -> str:
        return (f"SensorLectura(sensor={self.sensor_id}, tipo={self.tipo.value}, "
                f"valor={self.valor} {self.unidad}, residente={self.residente_id})")
    
    def __repr__(self) -> str:
        return self.__str__()