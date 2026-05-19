from abc import ABC, abstractmethod
from typing import List, Optional
from entities.alerta import Alerta


class IAlertRepository(ABC):
    """
    Interfaz para persistencia de alertas.
    
    Define el contrato para almacenar y recuperar alertas,
    permitiendo diferentes implementaciones (memoria, base de datos, archivo).
    """
    
    @abstractmethod
    def guardar(self, alerta: Alerta) -> bool:
        """
        Guarda una alerta en el repositorio.
        
        Args:
            alerta (Alerta): Alerta a guardar
            
        Returns:
            bool: True si se guardó exitosamente, False en caso contrario
        """
        pass
    
    @abstractmethod
    def obtener_todas(self) -> List[Alerta]:
        """
        Obtiene todas las alertas almacenadas.
        
        Returns:
            List[Alerta]: Lista de todas las alertas
        """
        pass
    
    @abstractmethod
    def obtener_por_residente(self, residente_id: str) -> List[Alerta]:
        """
        Obtiene las alertas de un residente específico.
        
        Args:
            residente_id (str): ID del residente
            
        Returns:
            List[Alerta]: Lista de alertas del residente
        """
        pass
    
    @abstractmethod
    def obtener_criticas(self) -> List[Alerta]:
        """
        Obtiene solo las alertas críticas.
        
        Returns:
            List[Alerta]: Lista de alertas críticas
        """
        pass