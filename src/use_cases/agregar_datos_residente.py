from typing import Optional
from entities.sensor_lectura import SensorLectura
from entities.alerta import Alerta


class AgregarDatosResidente:
    """
    Caso de uso para validar y agregar datos de lectura de sensores.
    
    Responsabilidad: Validar que las lecturas de sensores sean coherentes
    y agregarlas al sistema para su posterior procesamiento.
    """
    
    def __init__(self, alert_repository):
        """
        Inicializa el caso de uso.
        
        Args:
            alert_repository: Repositorio para persistir alertas
        """
        self.alert_repository = alert_repository
        self._lecturas_recibidas = 0
    
    def ejecutar(self, lectura: SensorLectura) -> bool:
        """
        Ejecuta el caso de uso para agregar una lectura de sensor.
        
        Args:
            lectura (SensorLectura): Lectura del sensor a procesar
            
        Returns:
            bool: True si la lectura fue agregada exitosamente, False en caso contrario
        """
        if not self._validar_lectura(lectura):
            return False
        
        self._lecturas_recibidas += 1
        return True
    
    def _validar_lectura(self, lectura: SensorLectura) -> bool:
        """
        Valida que la lectura del sensor sea coherente.
        
        Args:
            lectura (SensorLectura): Lectura a validar
            
        Returns:
            bool: True si es válida, False en caso contrario
        """
        if lectura is None:
            return False
        
        if not lectura.sensor_id:
            return False
        
        if lectura.valor is None:
            return False
        
        if lectura.tipo is None:
            return False
        
        return True
    
    def obtener_estadisticas(self) -> dict:
        """
        Obtiene estadísticas de lecturas procesadas.
        
        Returns:
            dict: Diccionario con estadísticas
        """
        return {
            "total_lecturas": self._lecturas_recibidas
        }