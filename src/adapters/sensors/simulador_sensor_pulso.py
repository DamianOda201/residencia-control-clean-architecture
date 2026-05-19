import random
from datetime import datetime
from typing import Optional
from interfaces.i_sensor_reader import ISensorReader
from entities.sensor_lectura import SensorLectura
from entities.enums import TipoSensor


class SimuladorSensorPulso(ISensorReader):
    """
    Simulador de sensor de pulso cardíaco.
    
    Genera lecturas aleatorias de pulso para pruebas,
    incluyendo valores normales y anómalos.
    """
    
    def __init__(self, residente_id: str, sensor_id: str = "SENSOR-PULSO-001"):
        """
        Inicializa el simulador.
        
        Args:
            residente_id (str): ID del residente asociado
            sensor_id (str): ID del sensor
        """
        self.residente_id = residente_id
        self.sensor_id = sensor_id
        self._lecturas_generadas = 0
        self._probabilidad_anomalia = 0.2  # 20% de probabilidad de valor anómalo
    
    def leer_sensor(self) -> Optional[SensorLectura]:
        """
        Genera una lectura simulada de pulso.
        
        Returns:
            Optional[SensorLectura]: Lectura simulada
        """
        if random.random() < self._probabilidad_anomalia:
            valor = self._generar_valor_anomalo()
        else:
            valor = self._generar_valor_normal()
        
        self._lecturas_generadas += 1
        
        return SensorLectura(
            sensor_id=self.sensor_id,
            tipo=TipoSensor.PULSO,
            valor=valor,
            residente_id=self.residente_id,
            timestamp=datetime.now(),
            unidad="bpm"
        )
    
    def _generar_valor_normal(self) -> float:
        """Genera un valor de pulso normal (60-100 bpm)"""
        return round(random.uniform(60, 100), 1)
    
    def _generar_valor_anomalo(self) -> float:
        """Genera un valor de pulso anómalo"""
        if random.random() < 0.5:
            return round(random.uniform(35, 49), 1)  # Pulso bajo
        else:
            return round(random.uniform(121, 160), 1)  # Pulso alto
    
    def hay_datos_disponibles(self) -> bool:
        """Siempre hay datos disponibles en el simulador"""
        return True
    
    def configurar_probabilidad_anomalia(self, probabilidad: float):
        """
        Configura la probabilidad de generar valores anómalos.
        
        Args:
            probabilidad (float): Probabilidad entre 0.0 y 1.0
        """
        self._probabilidad_anomalia = max(0.0, min(1.0, probabilidad))