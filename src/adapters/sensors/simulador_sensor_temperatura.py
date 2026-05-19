import random
from datetime import datetime
from typing import Optional
from interfaces.i_sensor_reader import ISensorReader
from entities.sensor_lectura import SensorLectura
from entities.enums import TipoSensor


class SimuladorSensorTemperatura(ISensorReader):
    """
    Simulador de sensor de temperatura corporal.
    
    Genera lecturas aleatorias de temperatura para pruebas.
    """
    
    def __init__(self, residente_id: str, sensor_id: str = "SENSOR-TEMP-001"):
        """
        Inicializa el simulador.
        
        Args:
            residente_id (str): ID del residente asociado
            sensor_id (str): ID del sensor
        """
        self.residente_id = residente_id
        self.sensor_id = sensor_id
        self._lecturas_generadas = 0
        self._probabilidad_fiebre = 0.15  # 15% de probabilidad de fiebre
    
    def leer_sensor(self) -> Optional[SensorLectura]:
        """
        Genera una lectura simulada de temperatura.
        
        Returns:
            Optional[SensorLectura]: Lectura simulada
        """
        if random.random() < self._probabilidad_fiebre:
            valor = self._generar_fiebre()
        else:
            valor = self._generar_temperatura_normal()
        
        self._lecturas_generadas += 1
        
        return SensorLectura(
            sensor_id=self.sensor_id,
            tipo=TipoSensor.TEMPERATURA_CORPORAL,
            valor=valor,
            residente_id=self.residente_id,
            timestamp=datetime.now(),
            unidad="°C"
        )
    
    def _generar_temperatura_normal(self) -> float:
        """Genera una temperatura corporal normal (36.0-37.5°C)"""
        return round(random.uniform(36.0, 37.5), 1)
    
    def _generar_fiebre(self) -> float:
        """Genera una temperatura con fiebre (38.0-40.0°C)"""
        return round(random.uniform(38.0, 40.0), 1)
    
    def hay_datos_disponibles(self) -> bool:
        """Siempre hay datos disponibles en el simulador"""
        return True