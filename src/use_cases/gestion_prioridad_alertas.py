from typing import List, Optional
from entities.alerta import Alerta
from entities.enums import NivelSeveridad


class GestionPrioridadAlertas:
    """
    Caso de uso para gestionar la prioridad y filtrado de alertas.
    
    Responsabilidad: Clasificar alertas por prioridad, filtrar 
    duplicados y determinar el orden de notificación.
    """
    
    def __init__(self, alert_repository):
        """
        Inicializa el caso de uso.
        
        Args:
            alert_repository: Repositorio para persistir alertas
        """
        self.alert_repository = alert_repository
        self._alertas_procesadas = 0
        self._alertas_filtradas = 0
    
    def ejecutar(self, alertas: List[Alerta]) -> List[Alerta]:
        """
        Procesa un conjunto de alertas aplicando prioridades.
        
        Args:
            alertas (List[Alerta]): Lista de alertas a procesar
            
        Returns:
            List[Alerta]: Lista ordenada por prioridad (más críticas primero)
        """
        self._alertas_procesadas += len(alertas)
        
        alertas_validas = self._filtrar_duplicados(alertas)
        alertas_priorizadas = self._ordenar_por_prioridad(alertas_validas)
        
        return alertas_priorizadas
    
    def _filtrar_duplicados(self, alertas: List[Alerta]) -> List[Alerta]:
        """
        Filtra alertas duplicadas recientes.
        
        Args:
            alertas (List[Alerta]): Lista de alertas
            
        Returns:
            List[Alerta]: Lista sin duplicados
        """
        alertas_unicas = []
        ids_vistos = set()
        
        for alerta in alertas:
            clave = f"{alerta.residente_id}-{alerta.tipo.value}"
            
            if clave not in ids_vistos:
                alertas_unicas.append(alerta)
                ids_vistos.add(clave)
            else:
                self._alertas_filtradas += 1
        
        return alertas_unicas
    
    def _ordenar_por_prioridad(self, alertas: List[Alerta]) -> List[Alerta]:
        """
        Ordena las alertas por nivel de severidad.
        
        Args:
            alertas (List[Alerta]): Lista de alertas
            
        Returns:
            List[Alerta]: Lista ordenada (CRITICA > ALTA > MEDIA > BAJA)
        """
        prioridad = {
            NivelSeveridad.CRITICA: 0,
            NivelSeveridad.ALTA: 1,
            NivelSeveridad.MEDIA: 2,
            NivelSeveridad.BAJA: 3
        }
        
        return sorted(alertas, key=lambda a: prioridad.get(a.severidad, 4))
    
    def obtener_alertas_criticas(self, alertas: List[Alerta]) -> List[Alerta]:
        """
        Obtiene solo las alertas que requieren acción inmediata.
        
        Args:
            alertas (List[Alerta]): Lista de alertas
            
        Returns:
            List[Alerta]: Alertas críticas y altas
        """
        return [a for a in alertas if a.requiere_accion_inmediata()]
    
    def obtener_estadisticas(self) -> dict:
        """
        Obtiene estadísticas del procesamiento.
        
        Returns:
            dict: Diccionario con estadísticas
        """
        return {
            "total_procesadas": self._alertas_procesadas,
            "total_filtradas": self._alertas_filtradas
        }