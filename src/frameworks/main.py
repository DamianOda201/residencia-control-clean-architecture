#!/usr/bin/env python3
"""
Centro de Control Central de Residencia - Prototipo
Implementación con Clean Architecture

Este módulo es el punto de entrada del sistema y orquesta
todos los componentes del centro de control.
"""

import sys
import time
from datetime import datetime

# Agregar el path src al sys.path para imports
sys.path.insert(0, 'src')

from frameworks.config import Config
from entities.residente import Residente
from adapters.sensors.simulador_sensor_pulso import SimuladorSensorPulso
from adapters.sensors.simulador_sensor_temperatura import SimuladorSensorTemperatura
from adapters.sensors.simulador_sensor_caida import SimuladorSensorCaida
from adapters.notifications.console_notifier import ConsoleNotifier
from adapters.notifications.log_file_notifier import LogFileNotifier
from adapters.persistence.in_memory_alert_repository import InMemoryAlertRepository
from use_cases.agregar_datos_residente import AgregarDatosResidente
from use_cases.evaluar_umbrales_alerta import EvaluarUmbralesYGenerarAlerta
from use_cases.gestion_prioridad_alertas import GestionPrioridadAlertas


class CentroControlResidencia:
    """
    Centro de Control Central de la Residencia.
    
    Orquesta todos los componentes del sistema:
    - Recibe datos de sensores
    - Evalúa umbrales
    - Genera y prioriza alertas
    - Notifica a personal y externos
    """
    
    def __init__(self):
        """Inicializa el centro de control con todos sus componentes"""
        print("=" * 70)
        print("CENTRO DE CONTROL CENTRAL DE RESIDENCIA")
        print("Sistema de Monitorización de Personas Mayores")
        print("=" * 70)
        print()
        
        # Inicializar repositorio
        self.alert_repository = InMemoryAlertRepository()
        
        # Inicializar casos de uso
        self.agregar_datos = AgregarDatosResidente(self.alert_repository)
        self.evaluar_umbrales = EvaluarUmbralesYGenerarAlerta(self.alert_repository)
        self.gestion_prioridad = GestionPrioridadAlertas(self.alert_repository)
        
        # Inicializar notificadores
        self.console_notifier = ConsoleNotifier()
        self.log_notifier = LogFileNotifier(Config.ARCHIVO_LOG)
        
        # Inicializar residentes
        self.residentes = self._inicializar_residentes()
        
        # Inicializar sensores
        self.sensores = self._inicializar_sensores()
        
        print(f"✓ Sistema inicializado con {len(self.residentes)} residentes")
        print(f"✓ Sensores configurados: {len(self.sensores)} sensores")
        print()
    
    def _inicializar_residentes(self) -> list:
        """
        Inicializa la lista de residentes de prueba.
        
        Returns:
            list: Lista de objetos Residente
        """
        residentes = []
        for res_data in Config.RESIDENTES_PRUEBA:
            residente = Residente(
                id=res_data["id"],
                nombre=res_data["nombre"],
                edad=res_data["edad"],
                habitacion=res_data["habitacion"]
            )
            residentes.append(residente)
            print(f"  Residente: {residente.nombre} ({residente.id}) - Hab: {residente.habitacion}")
        
        return residentes
    
    def _inicializar_sensores(self) -> dict:
        """
        Inicializa los sensores para cada residente.
        
        Returns:
            dict: Diccionario de sensores por residente
        """
        sensores = {}
        
        for residente in self.residentes:
            sensores[residente.id] = {
                "pulso": SimuladorSensorPulso(residente.id),
                "temperatura": SimuladorSensorTemperatura(residente.id),
                "caida": SimuladorSensorCaida(residente.id)
            }
        
        return sensores
    
    def ejecutar_simulacion(self):
        """
        Ejecuta la simulación del sistema.
        
        Simula la lectura de sensores, evaluación de umbrales
        y generación de alertas durante un período configurado.
        """
        print("\n" + "=" * 70)
        print("INICIANDO SIMULACIÓN")
        print(f"Duración: {Config.DURACION_SIMULACION_SEGUNDOS} segundos")
        print(f"Frecuencia: {Config.FRECUENCIA_MUESTREO_SEGUNDOS} segundos")
        print("=" * 70)
        print()
        
        inicio = time.time()
        iteracion = 0
        
        try:
            while (time.time() - inicio) < Config.DURACION_SIMULACION_SEGUNDOS:
                iteracion += 1
                print(f"\n--- Iteración {iteracion} - {datetime.now().strftime('%H:%M:%S')} ---")
                
                # Procesar cada residente
                for residente in self.residentes:
                    self._procesar_residente(residente)
                
                # Mostrar estadísticas parciales
                self._mostrar_estadisticas_parciales()
                
                # Esperar siguiente iteración
                time.sleep(Config.FRECUENCIA_MUESTREO_SEGUNDOS)
        
        except KeyboardInterrupt:
            print("\n\nSimulación interrumpida por el usuario")
        
        finally:
            self._mostrar_reporte_final()
    
    def _procesar_residente(self, residente):
        """
        Procesa las lecturas de sensores de un residente.
        
        Args:
            residente (Residente): Residente a procesar
        """
        sensores_residente = self.sensores[residente.id]
        
        # Leer y procesar sensor de pulso
        lectura_pulso = sensores_residente["pulso"].leer_sensor()
        if lectura_pulso:
            self._procesar_lectura(lectura_pulso)
        
        # Leer y procesar sensor de temperatura
        lectura_temp = sensores_residente["temperatura"].leer_sensor()
        if lectura_temp:
            self._procesar_lectura(lectura_temp)
        
        # Leer y procesar sensor de caída
        lectura_caida = sensores_residente["caida"].leer_sensor()
        if lectura_caida:
            self._procesar_lectura(lectura_caida)
    
    def _procesar_lectura(self, lectura):
        """
        Procesa una lectura de sensor completa.
        
        Args:
            lectura (SensorLectura): Lectura a procesar
        """
        # Agregar datos (validación)
        if not self.agregar_datos.ejecutar(lectura):
            print(f"  ✗ Lectura inválida descartada: {lectura.tipo.value}")
            return
        
        # Evaluar umbrales y generar alerta si corresponde
        alerta = self.evaluar_umbrales.ejecutar(lectura)
        
        if alerta:
            # Gestionar prioridad
            alertas_procesadas = self.gestion_prioridad.ejecutar([alerta])
            
            # Notificar
            for alerta_procesada in alertas_procesadas:
                self.console_notifier.notificar(alerta_procesada)
                self.log_notifier.notificar(alerta_procesada)
        else:
            print(f"  ✓ {lectura.tipo.value}: {lectura.valor} {lectura.unidad} - Normal")
    
    def _mostrar_estadisticas_parciales(self):
        """Muestra estadísticas parciales de la simulación"""
        stats_agregar = self.agregar_datos.obtener_estadisticas()
        stats_evaluar = self.evaluar_umbrales.obtener_estadisticas()
        stats_gestion = self.gestion_prioridad.obtener_estadisticas()
        
        print("\n📊 Estadísticas parciales:")
        print(f"  Lecturas procesadas: {stats_agregar['total_lecturas']}")
        print(f"  Alertas generadas: {stats_evaluar['total_alertas']}")
        print(f"  Alertas filtradas: {stats_gestion['total_filtradas']}")
    
    def _mostrar_reporte_final(self):
        """Muestra el reporte final de la simulación"""
        print("\n" + "=" * 70)
        print("REPORTE FINAL DE SIMULACIÓN")
        print("=" * 70)
        
        # Estadísticas de casos de uso
        stats_agregar = self.agregar_datos.obtener_estadisticas()
        stats_evaluar = self.evaluar_umbrales.obtener_estadisticas()
        stats_gestion = self.gestion_prioridad.obtener_estadisticas()
        
        print("\n📊 RESUMEN DE PROCESAMIENTO:")
        print(f"  Total lecturas recibidas: {stats_agregar['total_lecturas']}")
        print(f"  Total alertas generadas: {stats_evaluar['total_alertas']}")
        print(f"  Alertas filtradas (duplicadas): {stats_gestion['total_filtradas']}")
        
        # Alertas por residente
        print("\n👥 ALERTAS POR RESIDENTE:")
        for residente in self.residentes:
            alertas_residente = self.alert_repository.obtener_por_residente(residente.id)
            criticas = [a for a in alertas_residente if a.requiere_accion_inmediata()]
            print(f"  {residente.nombre} ({residente.id}):")
            print(f"    - Total alertas: {len(alertas_residente)}")
            print(f"    - Críticas/Altas: {len(criticas)}")
        
        # Alertas críticas
        alertas_criticas = self.alert_repository.obtener_criticas()
        print(f"\n🚨 ALERTAS CRÍTICAS REQUIEREN ACCIÓN: {len(alertas_criticas)}")
        
        # Archivo de log
        print(f"\n💾 Log guardado en: {Config.ARCHIVO_LOG}")
        
        print("\n" + "=" * 70)
        print("SIMULACIÓN FINALIZADA")
        print("=" * 70)


def main():
    """Función principal del prototipo"""
    try:
        # Crear y ejecutar el centro de control
        centro_control = CentroControlResidencia()
        centro_control.ejecutar_simulacion()
        
    except Exception as e:
        print(f"\n❌ Error fatal en el sistema: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()