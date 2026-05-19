# Centro de Control Central de Residencia de Ancianos

Prototipo implementado con **Clean Architecture** para el sistema de monitorización de personas mayores.

## 📋 Descripción

Este prototipo simula el **Centro de Control Central** de una residencia de ancianos. El sistema se encarga de:
- Recibir datos simulados de sensores (pulso, temperatura corporal, caídas).
- Evaluar los datos contra umbrales configurados para detectar anomalías.
- Generar alertas priorizadas según su nivel de severidad.
- Notificar las alertas a través de diferentes canales (consola y logs).

---

## 🌍 Contexto Explícito del Sistema (De Entregable 1)

Para justificar las decisiones de diseño de esta arquitectura, el sistema se enmarca en el siguiente contexto operativo:

| Parámetro | Especificación |
| :--- | :--- |
| **Número de residencias** | 5 residencias, distribuidas en un radio máximo de 50 km. |
| **Usuarios concurrentes** | ~50 por residencia (30 residentes, 15 staff, 5 familiares conectados). |
| **Dispositivos embebidos** | - 30 wearables (pulso, temperatura, caídas)<br>- 20 sensores ambientales (temp, humedad, CO2)<br>- 15 sensores de puertas/ventanas<br>- 10 actuadores (alarmas, cerraduras) |
| **Frecuencia de muestreo** | - Sensores críticos (caída, pulso): **cada 2 segundos**<br>- Ambientales/Puertas: cada 30 segundos o por evento. |
| **Volumen transaccional** | ~2,500 eventos/min por residencia en hora pico (~42 eventos/seg). Tamaño medio: 200–500 bytes. |
| **Latencia máxima** | - Alerta crítica: < 2 segundos (end-to-end)<br>- Preventiva: < 30 segundos |
| **Protocolos** | Sensor → Pasarela: MQTT. Pasarela → Nube: MQTT/AMQP. Servicios: gRPC. Externos: REST/WebSockets. |

> **Nota Arquitectónica**: Este prototipo implementa la lógica de **evaluación de eventos críticos** que ocurriría en el centro de control, con una simulación adaptada para la frecuencia de 2 segundos.

---

## 🏗️ Arquitectura Limpia (Clean Architecture)

El código ha sido estructurado estrictamente bajo los principios de Clean Architecture para asegurar que la lógica de negocio sea independiente de los frameworks, bases de datos o interfaces de usuario.

### Estructura de Carpetas

```text
residencia-control/
├── src/
│   ├── entities/        # Entidades de dominio puro (Residente, Alerta, SensorLectura)
│   ├── use_cases/       # Casos de uso de la aplicación (EvaluarUmbrales, GestionarPrioridad)
│   ├── interfaces/      # Puertos/Contratos que define el dominio (IAlertRepository)
│   ├── adapters/        # Adaptadores de Interfaz (Simuladores, Notificadores consola/log)
│   └── frameworks/      # Detalles de infraestructura y punto de entrada (main.py, config.py)
├── tests/               # Pruebas automatizadas (simulación aislada)
├── Diagramas/           # Diagramas UML (PlantUML) del diseño
├── datos_simulacion.json # Configuración de datos estáticos
├── requirements.txt     # Dependencias de Python
└── README.md            # Este archivo
```

---

## 🚀 Cómo Ejecutar el Prototipo

El prototipo ha sido desarrollado en Python puro y no requiere dependencias externas complejas.

### 1. Requisitos Previos
- Python 3.8 o superior instalado en el sistema.

### 2. Ejecución
Para iniciar el simulador del Centro de Control, abre una terminal en la carpeta raíz del proyecto y ejecuta:

```bash
python src/frameworks/main.py
```

### 3. Salida Esperada
Al ejecutar el script, el sistema:
1. Inicializará los **residentes de prueba** y sus respectivos **sensores simulados**.
2. Comenzará una simulación en tiempo real (por defecto de 30 segundos).
3. Evaluará cada lectura (con una probabilidad configurada de generar lecturas anómalas o caídas).
4. Imprimirá en **consola** las alertas críticas generadas con formatos claros.
5. Guardará un registro persistente en el archivo `alertas_residencia.log`.
6. Al finalizar, mostrará un **reporte estadístico completo** de las lecturas procesadas y alertas generadas.

---

## 📊 Diagramas

Los diagramas arquitectónicos de este prototipo se encuentran en la carpeta `Diagramas/`. Están escritos en formato **PlantUML**.
- `Arquitectura Clean Architecture (Capas).puml`: Muestra la relación y dirección de dependencias entre las 4 capas.
- `Clases del Dominio (SOLO ENTIDADES).puml`: Detalla los objetos de dominio puros.
- `Casos de Uso (Use Cases).puml`: Muestra los servicios de aplicación y su interacción con los repositorios.
