# DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN

**Asignatura:** Arquitectura de Software  
**NRC:** 31501  
**Docente:** Ing. Alvaro Danilo Uyaguari  
**Integrantes:** Acosta Vergara Bryan Alejandro, Ayala Delgado Oscar Damian  
**Tema:** Prototipo Arquitectura Clean - Entregable 2 (Centro de Control Central)

---

## 1. Introducción y Selección del Componente

En base al diseño arquitectónico orientado a eventos planteado en el **Entregable 1**, para este segundo entregable se ha seleccionado implementar el **Centro de Control Central de la Residencia**. 

Este componente es el núcleo de la lógica de negocio, ya que se encarga de recibir de manera constante las lecturas de los sensores (simulando los eventos MQTT), procesarlas, evaluar los umbrales clínicos y ambientales, y finalmente orquestar la generación y prioridad de alertas para su notificación.

Se optó por implementar este componente utilizando **Arquitectura Limpia (Clean Architecture)** para asegurar que la lógica de dominio (umbrales médicos, severidad de alertas) sea completamente independiente de la tecnología subyacente de comunicación (bases de datos, red, interfaces gráficas).

---

## 2. Documentación del Contexto (Requisito Explícito)

Las decisiones arquitectónicas del código implementado responden al siguiente contexto de negocio (definido en el Entregable 1):

* **Volumen transaccional:** ~42 eventos/segundo por residencia.
* **Frecuencia de muestreo simulada:** Cada 2 segundos para eventos críticos (pulso y caídas).
* **Restricciones de latencia:** Menos de 2 segundos para alertas críticas.
* **Usuarios/Dispositivos:** 30 wearables, 20 sensores ambientales y 15 de puertas/ventanas.

*En el simulador desarrollado en Python, se ha configurado la lectura iterativa cada 2 segundos (`config.py`) para emular el flujo crítico de datos y verificar la capacidad del centro de control para clasificar la información en tiempo real.*

---

## 3. Implementación de Clean Architecture

El prototipo se divide estrictamente en 4 capas concéntricas:

1. **Enterprise Business Rules (Entities):** Contiene las clases `Residente`, `SensorLectura`, y `Alerta`. Estas clases no dependen de ningún framework o base de datos.
2. **Application Business Rules (Use Cases):** Casos de uso como `EvaluarUmbralesYGenerarAlerta` y `GestionPrioridadAlertas`. Orquestan el flujo de datos usando interfaces (puertos) para interactuar con la infraestructura.
3. **Interface Adapters:** Implementaciones concretas de las interfaces del dominio. Aquí residen los simuladores de sensores (`SimuladorSensorPulso`, etc.) que reemplazan al hardware real, y los notificadores (`ConsoleNotifier`, `LogFileNotifier`).
4. **Frameworks & Drivers:** El punto de entrada `main.py` y las configuraciones base.

---

## 4. Diagramas del Prototipo

A continuación se presentan los diagramas estructurales del sistema implementado:

### 4.1 Diagrama de Arquitectura (Capas)
*(Reemplaza la imagen de abajo con la captura de tu archivo 'Arquitectura Clean Architecture (Capas).puml' renderizado)*

![Diagrama de Arquitectura - Capas](Ruta_a_tu_imagen_de_Capas.png)

### 4.2 Diagrama de Entidades (Dominio)
*(Reemplaza la imagen de abajo con la captura de tu archivo 'Clases del Dominio (SOLO ENTIDADES).puml' renderizado)*

![Diagrama de Clases - Dominio](Ruta_a_tu_imagen_de_Entidades.png)

### 4.3 Diagrama de Casos de Uso
*(Reemplaza la imagen de abajo con la captura de tu archivo 'Casos de Uso (Use Cases).puml' renderizado)*

![Diagrama de Clases - Casos de Uso](Ruta_a_tu_imagen_de_Casos_De_Uso.png)

---

## 5. Simulación de Hardware y Salida (Output)

Cumpliendo con los requisitos del examen, el prototipo **simula las entradas (sensores)** mediante clases generadoras de datos estocásticos. No se requiere hardware real, pero se mantiene la fidelidad del dato clínico (ej. probablidad de registrar un pulso críticamente bajo o una caída).

La **salida del sistema** se evidencia mediante dos implementaciones del adaptador `IAlertNotifier`:
1. Una salida por **consola** que formatea las alertas con emojis y separadores visuales para destacar las prioridades en tiempo real.
2. Una salida persistente a un archivo `alertas_residencia.log` que funciona como un registro histórico inmutable para auditoría de emergencias.

---

## 6. Conclusión y Defensa Arquitectónica

* **Tolerancia a fallos e Independencia:** Al inyectar repositorios en memoria (`InMemoryAlertRepository`), garantizamos que el día que se conecte una base de datos real o un broker de mensajes (Kafka/RabbitMQ), los casos de uso permanecerán intactos, confirmando el cumplimiento del principio de Inversión de Dependencias (SOLID).
* **Simplicidad y Separación de Responsabilidades:** La evaluación de un paciente está encapsulada. El caso de uso que evalúa el pulso no es responsable de notificar la emergencia, separando claramente la lógica clínica de la lógica de infraestructura.

**Enlace al repositorio de código fuente:** [INSERTAR_TU_LINK_DE_GITHUB_AQUI]
