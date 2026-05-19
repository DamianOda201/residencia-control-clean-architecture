from typing import List
from interfaces.i_alert_repository import IAlertRepository
from entities.alerta import Alerta
from entities.enums import NivelSeveridad


class InMemoryAlertRepository(IAlertRepository):
    """
    Repositorio de alertas en memoria.
    
    Implementación simple que almacena alertas en memoria
    para desarrollo y pruebas.
    """
    
    def __init__(self):
        """Inicializa el repositorio en memoria"""
        self._alertas: List[Alerta] = []
    
    def guardar(self, alerta: Alerta) -> bool:
        """
        Guarda una alerta en memoria.
        
        Args:
            alerta (Alerta): Alerta a guardar
            
        Returns:
            bool: True si se guardó exitosamente
        """
        try:
            self._alertas.append(alerta)
            return True
        except Exception:
            return False
    
    def obtener_todas(self) -> List[Alerta]:
        """
        Obtiene todas las alertas almacenadas.
        
        Returns:
            List[Alerta]: Lista de todas las alertas
        """
        return self._alertas.copy()
    
    def obtener_por_residente(self, residente_id: str) -> List[Alerta]:
        """
        Obtiene las alertas de un residente específico.
        
        Args:
            residente_id (str): ID del residente
            
        Returns:
            List[Alerta]: Lista de alertas del residente
        """
        return [a for a in self._alertas if a.residente_id == residente_id]
    
    def obtener_criticas(self) -> List[Alerta]:
        """
        Obtiene solo las alertas críticas.
        
        Returns:
            List[Alerta]: Lista de alertas críticas
        """
        return [a for a in self._alertas 
                if a.severidad in [NivelSeveridad.CRITICA, NivelSeveridad.ALTA]]
    
    def limpiar(self):
        """Limpia todas las alertas del repositorio"""
        self._alertas.clear()
    
    def contar(self) -> int:
        """
        Obtiene el número total de alertas almacenadas.
        
        Returns:
            int: Número de alertas
        """
        return len(self._alertas)