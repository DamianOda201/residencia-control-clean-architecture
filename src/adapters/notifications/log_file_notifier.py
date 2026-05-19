import os
from datetime import datetime
from interfaces.i_alert_notifier import IAlertNotifier
from entities.alerta import Alerta


class LogFileNotifier(IAlertNotifier):
    """
    Notificador que escribe alertas en un archivo de log.
    
    Implementación que persiste las alertas en un archivo
    de texto para auditoría y análisis posterior.
    """
    
    def __init__(self, archivo_path: str = "alertas_residencia.log"):
        """
        Inicializa el notificador de archivo.
        
        Args:
            archivo_path (str): Ruta del archivo de log
        """
        self.archivo_path = archivo_path
        self._notificaciones_enviadas = 0
        self._inicializar_archivo()
    
    def _inicializar_archivo(self):
        """Crea el archivo de log si no existe"""
        if not os.path.exists(self.archivo_path):
            with open(self.archivo_path, 'w', encoding='utf-8') as f:
                f.write("=" * 70 + "\n")
                f.write("LOG DE ALERTAS - RESIDENCIA DE ANCIANOS\n")
                f.write(f"Inicio: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 70 + "\n\n")
    
    def notificar(self, alerta: Alerta) -> bool:
        """
        Escribe una alerta en el archivo de log.
        
        Args:
            alerta (Alerta): Alerta a notificar
            
        Returns:
            bool: True si se escribió exitosamente, False en caso contrario
        """
        try:
            with open(self.archivo_path, 'a', encoding='utf-8') as f:
                f.write(f"[{alerta.timestamp.strftime('%Y-%m-%d %H:%M:%S')}] ")
                f.write(f"[{alerta.severidad.name}] ")
                f.write(f"[{alerta.tipo.value}] ")
                f.write(f"Residente: {alerta.residente_id} - ")
                f.write(f"{alerta.mensaje}\n")
            
            self._notificaciones_enviadas += 1
            return True
        except Exception as e:
            print(f"Error al escribir en log: {e}")
            return False
    
    def notificar_multiple(self, alertas: list) -> int:
        """
        Escribe múltiples alertas en el archivo de log.
        
        Args:
            alertas (list): Lista de alertas a notificar
            
        Returns:
            int: Número de alertas notificadas exitosamente
        """
        exitosas = 0
        for alerta in alertas:
            if self.notificar(alerta):
                exitosas += 1
        return exitosas