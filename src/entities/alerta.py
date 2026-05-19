from datetime import datetime
from typing import Optional
from entities.enums import TipoAlerta, NivelSeveridad


class Alerta:
    """
    Entidad de dominio que representa una alerta generada por el sistema.
    
    Atributos:
        id (str): Identificador único de la alerta
        residente_id (str): Identificador del residente afectado
        tipo (TipoAlerta): Tipo de alerta
        severidad (NivelSeveridad): Nivel de severidad
        mensaje (str): Descripción de la alerta
        timestamp (datetime): Fecha y hora de generación
        atendida (bool): Indica si la alerta fue atendida
    """
    
    _contador = 0
    
    def __init__(self, residente_id: str, tipo: TipoAlerta, 
                 severidad: NivelSeveridad, mensaje: str,
                 timestamp: Optional[datetime] = None):
        Alerta._contador += 1
        self.id = f"ALR-{Alerta._contador:04d}"
        self.residente_id = residente_id
        self.tipo = tipo
        self.severidad = severidad
        self.mensaje = mensaje
        self.timestamp = timestamp or datetime.now()
        self.atendida = False
        self._notificada = False
    
    def marcar_atendida(self):
        """Marca la alerta como atendida"""
        self.atendida = True
    
    def marcar_notificada(self):
        """Marca la alerta como notificada a externos"""
        self._notificada = True
    
    def es_notificada(self) -> bool:
        """Verifica si la alerta fue notificada"""
        return self._notificada
    
    def requiere_accion_inmediata(self) -> bool:
        """Determina si la alerta requiere acción inmediata"""
        return self.severidad in [NivelSeveridad.ALTA, NivelSeveridad.CRITICA]
    
    def __str__(self) -> str:
        return (f"Alerta(id={self.id}, tipo={self.tipo.value}, "
                f"severidad={self.severidad.name}, residente={self.residente_id}, "
                f"mensaje='{self.mensaje}')")
    
    def __repr__(self) -> str:
        return self.__str__()