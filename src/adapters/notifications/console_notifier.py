from interfaces.i_alert_notifier import IAlertNotifier
from entities.alerta import Alerta
from entities.enums import NivelSeveridad


class ConsoleNotifier(IAlertNotifier):
    """
    Notificador que muestra alertas en consola.
    
    Implementación para desarrollo y pruebas que muestra
    las alertas formateadas en la salida estándar.
    """
    
    def __init__(self):
        """Inicializa el notificador de consola"""
        self._notificaciones_enviadas = 0
    
    def notificar(self, alerta: Alerta) -> bool:
        """
        Muestra una alerta en consola.
        
        Args:
            alerta (Alerta): Alerta a notificar
            
        Returns:
            bool: Siempre True (la consola siempre "recibe" el mensaje)
        """
        self._imprimir_alerta(alerta)
        self._notificaciones_enviadas += 1
        return True
    
    def notificar_multiple(self, alertas: list) -> int:
        """
        Muestra múltiples alertas en consola.
        
        Args:
            alertas (list): Lista de alertas a notificar
            
        Returns:
            int: Número de alertas notificadas
        """
        for alerta in alertas:
            self.notificar(alerta)
        return len(alertas)
    
    def _imprimir_alerta(self, alerta: Alerta):
        """
        Imprime una alerta formateada en consola.
        
        Args:
            alerta (Alerta): Alerta a imprimir
        """
        separador = "=" * 70
        emoji_severidad = self._obtener_emoji_severidad(alerta.severidad)
        
        print(f"\n{separador}")
        print(f"{emoji_severidad} ALERTA GENERADA {emoji_severidad}")
        print(separador)
        print(f"ID Alerta:      {alerta.id}")
        print(f"Tipo:           {alerta.tipo.value}")
        print(f"Severidad:      {alerta.severidad.name} {self._obtener_nivel_visual(alerta.severidad)}")
        print(f"Residente ID:   {alerta.residente_id}")
        print(f"Mensaje:        {alerta.mensaje}")
        print(f"Timestamp:      {alerta.timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Requiere Acción: {'SÍ - INMEDIATA' if alerta.requiere_accion_inmediata() else 'No urgente'}")
        print(separador)
    
    def _obtener_emoji_severidad(self, severidad: NivelSeveridad) -> str:
        """Obtiene un emoji según la severidad"""
        emojis = {
            NivelSeveridad.CRITICA: "🚨",
            NivelSeveridad.ALTA: "⚠️",
            NivelSeveridad.MEDIA: "ℹ️",
            NivelSeveridad.BAJA: "💡"
        }
        return emojis.get(severidad, "📋")
    
    def _obtener_nivel_visual(self, severidad: NivelSeveridad) -> str:
        """Obtiene una representación visual de la severidad"""
        niveles = {
            NivelSeveridad.CRITICA: "[CRÍTICO]",
            NivelSeveridad.ALTA: "[ALTO]",
            NivelSeveridad.MEDIA: "[MEDIO]",
            NivelSeveridad.BAJA: "[BAJO]"
        }
        return niveles.get(severidad, "")