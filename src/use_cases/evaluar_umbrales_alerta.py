from typing import Optional
from entities.sensor_lectura import SensorLectura
from entities.alerta import Alerta
from entities.enums import TipoAlerta, NivelSeveridad, TipoSensor


class EvaluarUmbralesYGenerarAlerta:
    """
    Caso de uso para evaluar umbrales y generar alertas.
    
    Responsabilidad: Analizar las lecturas de sensores contra umbrales
    predefinidos y generar alertas cuando se detecten anomalías.
    """
    
    # Umbrales configurables del dominio
    UMBRALES = {
        TipoSensor.PULSO: {
            "min": 50,
            "max": 120,
            "unidad": "bpm"
        },
        TipoSensor.TEMPERATURA_CORPORAL: {
            "min": 35.0,
            "max": 38.0,
            "unidad": "°C"
        },
        TipoSensor.TEMPERATURA_AMBIENTAL: {
            "min": 18.0,
            "max": 26.0,
            "unidad": "°C"
        }
    }
    
    def __init__(self, alert_repository):
        """
        Inicializa el caso de uso.
        
        Args:
            alert_repository: Repositorio para persistir alertas
        """
        self.alert_repository = alert_repository
        self._alertas_generadas = 0
    
    def ejecutar(self, lectura: SensorLectura) -> Optional[Alerta]:
        """
        Evalúa la lectura y genera una alerta si es necesario.
        
        Args:
            lectura (SensorLectura): Lectura del sensor a evaluar
            
        Returns:
            Optional[Alerta]: Alerta generada o None si no hay anomalía
        """
        alerta = None
        
        if lectura.tipo == TipoSensor.PULSO:
            alerta = self._evaluar_pulso(lectura)
        elif lectura.tipo == TipoSensor.TEMPERATURA_CORPORAL:
            alerta = self._evaluar_temperatura_corporal(lectura)
        elif lectura.tipo == TipoSensor.CAIDA:
            alerta = self._evaluar_caida(lectura)
        
        if alerta:
            self.alert_repository.guardar(alerta)
            self._alertas_generadas += 1
        
        return alerta
    
    def _evaluar_pulso(self, lectura: SensorLectura) -> Optional[Alerta]:
        """
        Evalúa la lectura de pulso cardíaco.
        
        Args:
            lectura (SensorLectura): Lectura de pulso
            
        Returns:
            Optional[Alerta]: Alerta si el pulso es anómalo
        """
        umbrales = self.UMBRALES[TipoSensor.PULSO]
        
        if lectura.valor < umbrales["min"]:
            return Alerta(
                residente_id=lectura.residente_id or "DESCONOCIDO",
                tipo=TipoAlerta.PULSO_ANOMALO,
                severidad=NivelSeveridad.CRITICA,
                mensaje=f"Pulso críticamente bajo: {lectura.valor} {umbrales['unidad']} (mín: {umbrales['min']})"
            )
        elif lectura.valor > umbrales["max"]:
            severidad = NivelSeveridad.ALTA if lectura.valor > 140 else NivelSeveridad.MEDIA
            return Alerta(
                residente_id=lectura.residente_id or "DESCONOCIDO",
                tipo=TipoAlerta.PULSO_ANOMALO,
                severidad=severidad,
                mensaje=f"Pulso elevado: {lectura.valor} {umbrales['unidad']} (máx: {umbrales['max']})"
            )
        
        return None
    
    def _evaluar_temperatura_corporal(self, lectura: SensorLectura) -> Optional[Alerta]:
        """
        Evalúa la lectura de temperatura corporal.
        
        Args:
            lectura (SensorLectura): Lectura de temperatura
            
        Returns:
            Optional[Alerta]: Alerta si la temperatura es extrema
        """
        umbrales = self.UMBRALES[TipoSensor.TEMPERATURA_CORPORAL]
        
        if lectura.valor < umbrales["min"]:
            return Alerta(
                residente_id=lectura.residente_id or "DESCONOCIDO",
                tipo=TipoAlerta.TEMPERATURA_EXTREMA,
                severidad=NivelSeveridad.ALTA,
                mensaje=f"Temperatura corporal baja: {lectura.valor} {umbrales['unidad']} (mín: {umbrales['min']})"
            )
        elif lectura.valor > umbrales["max"]:
            severidad = NivelSeveridad.CRITICA if lectura.valor > 39.0 else NivelSeveridad.ALTA
            return Alerta(
                residente_id=lectura.residente_id or "DESCONOCIDO",
                tipo=TipoAlerta.TEMPERATURA_EXTREMA,
                severidad=severidad,
                mensaje=f"Fiebre detectada: {lectura.valor} {umbrales['unidad']} (máx: {umbrales['max']})"
            )
        
        return None
    
    def _evaluar_caida(self, lectura: SensorLectura) -> Optional[Alerta]:
        """
        Evalúa la detección de caída.
        
        Args:
            lectura (SensorLectura): Lectura de sensor de caída
            
        Returns:
            Optional[Alerta]: Alerta crítica si se detecta caída
        """
        if lectura.valor == True:
            return Alerta(
                residente_id=lectura.residente_id or "DESCONOCIDO",
                tipo=TipoAlerta.CAIDA_DETECTADA,
                severidad=NivelSeveridad.CRITICA,
                mensaje="¡CAÍDA DETECTADA! Requiere atención inmediata"
            )
        
        return None
    
    def obtener_estadisticas(self) -> dict:
        """
        Obtiene estadísticas de alertas generadas.
        
        Returns:
            dict: Diccionario con estadísticas
        """
        return {
            "total_alertas": self._alertas_generadas
        }