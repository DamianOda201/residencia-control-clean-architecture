from abc import ABC, abstractmethod
from entities.alerta import Alerta


class IAlertNotifier(ABC):
    """
    Interfaz para notificación de alertas.
    
    Define el contrato para notificar alertas a diferentes destinos
    (consola, archivo, email, SMS, servicios externos).
    """
    
    @abstractmethod
    def notificar(self, alerta: Alerta) -> bool:
        """
        Notifica una alerta.
        
        Args:
            alerta (Alerta): Alerta a notificar
            
        Returns:
            bool: True si la notificación fue exitosa, False en caso contrario
        """
        pass
    
    @abstractmethod
    def notificar_multiple(self, alertas: list) -> int:
        """
        Notifica múltiples alertas.
        
        Args:
            alertas (list): Lista de alertas a notificar
            
        Returns:
            int: Número de alertas notificadas exitosamente
        """
        pass