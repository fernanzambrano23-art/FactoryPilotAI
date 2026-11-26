
# FactoryPilot AI V2.0

### Simulador inteligente de líneas productivas

**Universidad Politécnica Estatal del Carchi — UPEC**

**Carrera:** Ingeniería en Logística y Transporte

**Año:** 2026

## Integrantes

- Christina
- Fernanda
- Paulina
- María José

## Descripción del proyecto

FactoryPilot AI es un aplicativo web desarrollado para
diseñar, configurar y simular líneas de producción mediante
eventos discretos e inteligencia artificial.

Permite analizar diferentes escenarios productivos,
identificar cuellos de botella, reducir tiempos de espera
y apoyar la toma de decisiones logísticas.

## Funcionalidades principales

- Constructor visual de 3 a 6 estaciones productivas.
- Configuración de tiempos de procesamiento.
- Asignación de operarios compartidos o por estación.
- Simulación de eventos discretos.
- Animación de maquinaria, operarios y productos.
- Indicadores de productividad y utilización.
- Comparación de tres escenarios.
- Proyección de producción.
- Inteligencia artificial local gratuita.
- Comandos mediante texto y voz.
- Integración con herramientas MCP.
- Guardado de modelos en SQLite.
- Instalación e inicio automático en Windows.

## Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| Python 3.13 | Lenguaje de programación |
| Django | Desarrollo web |
| SQLite | Base de datos |
| SimPy | Motor de simulación |
| HTML, CSS y JavaScript | Interfaz visual |
| Ollama | Inteligencia artificial local |
| Qwen2.5:1.5b | Interpretación de instrucciones |
| Web Speech API | Reconocimiento de voz |
| MCP | Comunicación con agentes externos |

## Instalación

1. Descargar el repositorio mediante Code > Download ZIP.
2. Extraer el archivo ZIP.
3. Instalar Python 3.13 y Ollama.
4. Abrir la carpeta FactoryPilotAI_Entrega_Final.
5. Ejecutar instalar.bat.
6. Ejecutar iniciar.bat.

El aplicativo se abrirá en:

http://127.0.0.1:8000/

### Programas necesarios

- Python: https://www.python.org/downloads/
- Ollama: https://ollama.com/download/windows

No se requieren claves API de pago.

## Inteligencia artificial

El asistente permite interpretar instrucciones como:

- Necesito tres trabajadores.
- Asigna cinco operarios y simula seis horas.
- Estación 2 a 5 minutos.
- Compara escenarios.

Ollama interpreta las instrucciones y SimPy realiza
los cálculos de simulación.

## Resultados de simulación

Caso de estudio con tres estaciones productivas,
una jornada de ocho horas y llegadas cada cuatro minutos.

| Escenario | Operarios | Producción | Espera media |
|---|---:|---:|---:|
| Inicial | 2 | 63 | 38.91 min |
| Más operarios | 3 | 78 | 22.65 min |
| Mejora de estación | 3 | 94 | 15.41 min |

La mejor alternativa productiva fue mejorar la estación
de ensamblaje junto con el incremento de personal.

## Validación matemática

| Indicador | Manual | Simulación |
|---|---:|---:|
| Producción | 78 | 78 |
| Productividad por hora | 9.75 | 9.75 |
| Productos pendientes | 42 | 42 |
| Proyección de cinco jornadas | 390 | 390 |

Se obtuvo una coincidencia del 100 % en los cuatro
indicadores evaluados para el caso controlado.

## Integración MCP

El sistema incorpora seis herramientas:

- configurar_modelo
- consultar_modelo
- asignar_operarios
- ejecutar_simulacion
- comparar_escenarios
- consultar_resultados

La conexión MCP fue comprobada mediante un cliente
que configuró el modelo y ejecutó la simulación.

## Documentación completa

[Consultar manual técnico y de usuario](./FactoryPilotAI_Entrega_Final/README.md)

[Acceder al código fuente](./FactoryPilotAI_Entrega_Final/)

## Limitaciones

El aplicativo está destinado al uso académico local.
Los tiempos de procesamiento son deterministas y no
se consideran averías ni costos operativos.

La IA puede interpretar incorrectamente algunas órdenes.
El servidor MCP mantiene un estado independiente
de la interfaz web.

La instalación en una segunda computadora está pendiente
de comprobación.

## Estado del proyecto

Versión 2.0 — Prototipo académico funcional.

Desarrollado para apoyar la toma de decisiones
en logística de producción.

UPEC — 2026.
