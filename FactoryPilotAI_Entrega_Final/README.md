
# FactoryPilot AI — V2.0

## Diseñador de líneas productivas inteligentes

Proyecto académico de Ingeniería en Logística y Transporte.
Universidad Politécnica Estatal del Carchi (UPEC).

### Integrantes

- Christina
- Fernanda
- Paulina
- María José

## 1. Descripción del aplicativo

FactoryPilot AI es una aplicación web que permite diseñar,
configurar y simular líneas de producción mediante eventos
discretos.

El aplicativo facilita el análisis de la producción, los
tiempos de espera, la utilización de recursos humanos y
la identificación de cuellos de botella.

Integra inteligencia artificial local para interpretar
instrucciones mediante texto y voz.

## 2. Objetivo

Desarrollar un simulador de líneas productivas inteligentes
que permita comparar diferentes configuraciones de estaciones
y operarios, con la finalidad de mejorar la productividad
y reducir los tiempos de espera.

## 3. Tecnologías utilizadas

- Python 3.13.
- Django 5.2.
- SQLite.
- SimPy.
- HTML, CSS y JavaScript.
- Ollama.
- Modelo Qwen2.5:1.5b.
- Web Speech API.
- Model Context Protocol (MCP).

## 4. Requisitos de instalación

- Computadora con Windows.
- Python 3.13 instalado.
- Ollama instalado.
- Navegador Google Chrome o Microsoft Edge.
- Conexión a Internet para la instalación inicial.
- Memoria RAM y almacenamiento suficientes.

Visual Studio Code es opcional para ejecutar el aplicativo,
pero se recomienda para revisar o modificar el código.

Descargas oficiales:

Python:
https://www.python.org/downloads/

Ollama:
https://ollama.com/download/windows

Visual Studio Code:
https://code.visualstudio.com/

## 5. Instalación del aplicativo

1. Extraer la carpeta ZIP.
2. Instalar Python 3.13 y Ollama.
3. Abrir la carpeta FactoryPilotAI_Entrega_Final.
4. Ejecutar instalar.bat.
5. Completar la instalación de las dependencias.
6. Ejecutar iniciar.bat.
7. Abrir el aplicativo en el navegador.

Dirección local:

http://127.0.0.1:8000/

El instalador crea el entorno virtual, aplica las
migraciones de SQLite y comprueba las dependencias.

Si Ollama está instalado, verifica la disponibilidad del
modelo Qwen2.5:1.5b y lo descarga cuando sea necesario.

No se requieren claves API de pago para utilizar la IA local.

## 6. Funcionalidades principales

- Creación de líneas de 3 a 6 estaciones desde la interfaz.
- Edición del nombre y tiempo de procesamiento.
- Reordenamiento de estaciones.
- Configuración de operarios compartidos.
- Asignación de operarios por estación.
- Configuración de jornadas laborales.
- Configuración de intervalos de llegada.
- Guardado y recuperación de modelos en SQLite.
- Simulación de eventos discretos.
- Representación visual de máquinas y operarios.
- Animación de productos y colas de espera.
- Control de velocidad de reproducción.
- Indicadores de rendimiento.
- Comparación de tres escenarios.
- Proyección de producción.
- Asistente inteligente mediante texto y voz.
- Herramientas MCP.

## 7. Manual de usuario

### Constructor

Permite agregar, eliminar, ordenar y modificar estaciones.
También permite configurar los tiempos de procesamiento,
los operarios, las horas de trabajo y las llegadas.

### Reproducción de eventos

Representa el comportamiento de las estaciones mediante
máquinas, bandas transportadoras, operarios y productos.

Permite visualizar los productos en espera, en proceso
y terminados durante la jornada simulada.

### Indicadores

El aplicativo presenta:

- Producción total.
- Productividad por hora.
- Tiempo promedio de espera.
- Productos pendientes.
- Utilización de operarios.
- Utilización de estaciones.
- Proyección de cinco jornadas.

### Comparación

Permite evaluar la situación inicial y dos alternativas,
presentando tablas, gráficos y una recomendación.

### Asistente

Permite introducir instrucciones mediante texto o voz.

La inteligencia artificial interpreta las instrucciones,
mientras que SimPy calcula los resultados reales.

## 8. Inteligencia artificial

El aplicativo utiliza Ollama y el modelo Qwen2.5:1.5b
mediante una API local.

La inteligencia artificial interpreta el lenguaje natural
y lo transforma en comandos del simulador.

Ejemplos:

- Necesito tres trabajadores.
- Asigna cinco operarios y simula seis horas.
- Estación 2 a 5 minutos.
- Llegadas cada tres minutos.
- Compara escenarios.

Si Ollama no está disponible, el aplicativo dispone de
un asistente alternativo basado en reglas.

La IA no calcula directamente los indicadores productivos.
Los resultados son obtenidos mediante SimPy.

El reconocimiento de voz requiere permisos de micrófono
y puede necesitar conexión a Internet según el navegador.

## 9. Integración MCP

El aplicativo incorpora seis herramientas:

1. configurar_modelo
2. consultar_modelo
3. asignar_operarios
4. ejecutar_simulacion
5. comparar_escenarios
6. consultar_resultados

Para comprobar la conexión MCP, ejecutar desde la terminal:

    .venv\Scripts\python.exe probar_mcp.py

La prueba realizada permitió configurar un modelo y
ejecutar la simulación mediante el protocolo MCP.

El servidor utiliza transporte stdio.

El estado del servidor MCP es independiente del constructor
web, aunque ambos utilizan el mismo motor de simulación.

## 10. Comparación de escenarios

Caso de demostración:

Estación 1: Preparación — 4 minutos.
Estación 2: Ensamblaje — 6 minutos.
Estación 3: Inspección — 5 minutos.

Jornada: 8 horas.
Llegadas: cada 4 minutos.
Modalidad: operarios compartidos.

| Escenario | Operarios | Producción | Espera media |
|---|---:|---:|---:|
| Inicial | 2 | 63 | 38.91 min |
| Más operarios | 3 | 78 | 22.65 min |
| Mejora de estación | 3 | 94 | 15.41 min |

La tercera alternativa incorpora un operario adicional
respecto al escenario inicial y reduce en un 20 % el
tiempo de procesamiento de la estación más lenta.

La recomendación fue mejorar la estación de ensamblaje,
debido al incremento de producción y la reducción de espera.

La recomendación se basa en el rendimiento productivo
y no incluye un análisis económico de implementación.

## 11. Validación matemática

Se utilizó una línea con tres estaciones y un operario
asignado a cada una.

Parámetros:

- Preparación: 4 minutos.
- Ensamblaje: 6 minutos.
- Inspección: 5 minutos.
- Jornada: 480 minutos.
- Intervalo de llegada: 4 minutos.
- Operarios: 3.

Tiempo de procesamiento del primer producto:

T = 4 + 6 + 5 = 15 minutos.

La estación de ensamblaje representa el cuello de botella,
con un tiempo de procesamiento de 6 minutos.

Producción esperada:

P = 1 + parte entera de ((480 - 15) / 6)

P = 78 unidades.

| Indicador | Manual | Simulación |
|---|---:|---:|
| Producción | 78 | 78 |
| Productividad por hora | 9.75 | 9.75 |
| Productos pendientes | 42 | 42 |
| Proyección de cinco jornadas | 390 | 390 |

Se obtuvo una coincidencia del 100 % en los cuatro
indicadores comprobados para este caso controlado.

La animación también finalizó con 78 productos terminados.

## 12. Supuestos y limitaciones

- Flujo productivo secuencial.
- Tiempos de procesamiento deterministas.
- Una máquina por estación.
- Un producto procesado simultáneamente por máquina.
- Colas de espera ilimitadas.
- Línea inicialmente vacía.
- No se consideran averías ni tiempos de traslado.
- No se consideran costos operativos.
- La espera promedio considera operaciones iniciadas.
- La proyección supone jornadas idénticas e independientes.
- La inteligencia artificial puede interpretar
  incorrectamente algunas instrucciones.
- Agregar operarios a una máquina no aumenta
  automáticamente su capacidad.
- El aplicativo está destinado al uso académico local.

## 13. Estructura del proyecto

factorypilot/
    Configuración de Django.

simulador/
    Motor de simulación y lógica del aplicativo.
    Incluye el asistente de inteligencia artificial.

templates/
    Interfaz gráfica.

db.sqlite3
    Base de datos.

manage.py
    Administración de Django.

mcp_server.py
    Servidor MCP.

probar_mcp.py
    Prueba de conexión MCP.

instalar.bat
    Instalador del aplicativo.

iniciar.bat
    Inicio automático.

requirements.txt
    Dependencias de Python.

README.md
    Documentación del proyecto.

## 14. Pruebas realizadas

- Verificación de Django.
- Tres pruebas automatizadas superadas.
- Simulación de líneas productivas.
- Asignación de operarios.
- Interpretación de instrucciones mediante Ollama.
- Reconocimiento de voz.
- Ejecución de herramientas MCP.
- Validación matemática.
- Validación de la reproducción de eventos.
- Comprobación del instalador.
- Comprobación del inicio automático.

Las pruebas se realizaron en el equipo de desarrollo.

## 15. Conclusión

FactoryPilot AI permitió representar y analizar una línea
productiva mediante simulación de eventos discretos.

La integración de inteligencia artificial, reconocimiento
de voz y herramientas MCP facilitó la interacción con
el modelo de simulación.

La comparación de escenarios permitió identificar
oportunidades para aumentar la producción y disminuir
los tiempos de espera.

El aplicativo constituye una herramienta académica de
apoyo a la toma de decisiones en logística de producción.

## 16. Estado de entrega

Versión: 2.0.
Año: 2026.
Uso: académico.
Modalidad: ejecución local.

El proyecto incluye código fuente, base de datos,
dependencias declaradas, instalador, archivo de inicio,
documentación y prueba MCP.

No se incluyen claves API, entornos virtuales ni modelos
de inteligencia artificial descargados.

La instalación en una segunda computadora queda pendiente
de comprobación.
