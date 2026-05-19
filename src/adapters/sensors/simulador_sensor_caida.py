import random
from datetime import datetime
from typing import Optional
from interfaces.i_sensor_reader import ISensorReader
from entities.sensor_lectura import SensorLectura
from entities.enums import TipoSensor


class SimuladorSensorCaida(ISensorReader):
    """
    Simulador de sensor de detección de caídas.
    
    Genera lecturas booleanas simulando detección de caídas.
    """
    
    def __init__(self, residente_id: str, sensor_id: str = "SENSOR-CAIDA-001"):
        """
        Inicializa el simulador.
        
        Args:
            residente_id (str): ID del residente asociado
            sensor_id (str): ID del sensor
        """
        self.residente_id = residente_id
        self.sensor_id = sensor_id
        self._lecturas_generadas = 0
        self._probabilidad_caida = 0.05  # 5% de probabilidad de caída
    
    def leer_sensor(self) -> Optional[SensorLectura]:
        """
        Genera una lectura simulada de detección de caída.
        
        Returns:
            Optional[SensorLectura]: Lectura simulada (True=caída, False=no caída)
        """
        caida_detectada = random.random() < self._probabilidad_caida
        self._lecturas_generadas += 1
        
        return SensorLectura(
            sensor_id=self.sensor_id,
            tipo=TipoSensor.CAIDA,
            valor=1.0 if caida_detectada else 0.0,
            residente_id=self.residente_id,
            timestamp=datetime.now(),
            unidad="boolean"
        )
    
    def hay_datos_disponibles(self) -> bool:
        """Siempre hay datos disponibles en el simulador"""
        return True
    
    def simular_caida(self) -> SensorLectura:
        """
        Fuerza una lectura de caída para pruebas.
        
        Returns:
            SensorLectura: Lectura con caída detectada
        """
        self._lecturas_generadas += 1
        return SensorLectura(
            sensor_id=self.sensor_id,
            tipo=TipoSensor.CAIDA,
            valor=1.0,
            residente_id=self.residente_id,
            timestamp=datetime.now(),
            unidad="boolean"
        )