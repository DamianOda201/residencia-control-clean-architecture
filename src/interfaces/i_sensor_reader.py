from abc import ABC, abstractmethod
from typing import Optional
from entities.sensor_lectura import SensorLectura


class ISensorReader(ABC):
    """
    Interfaz para lectura de sensores.
    
    Define el contrato para obtener lecturas de sensores,
    permitiendo diferentes implementaciones (simulador, hardware real, archivo).
    """
    
    @abstractmethod
    def leer_sensor(self) -> Optional[SensorLectura]:
        """
        Lee una lectura del sensor.
        
        Returns:
            Optional[SensorLectura]: Lectura del sensor o None si no hay datos
        """
        pass
    
    @abstractmethod
    def hay_datos_disponibles(self) -> bool:
        """
        Verifica si hay datos disponibles para leer.
        
        Returns:
            bool: True si hay datos, False en caso contrario
        """
        pass