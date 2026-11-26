
from mcp.server.fastmcp import FastMCP
from simulador.motor import simular, validar, DEFAULT, comparar
from copy import deepcopy

mcp = FastMCP("FactoryPilot AI")

modelo = deepcopy(DEFAULT)
ultimo_resultado = None


@mcp.tool()
def configurar_modelo(
    estaciones: list[dict],
    operarios: int,
    horas: float = 8,
    llegada: float = 4,
    modo_operarios: str = "compartidos"
) -> dict:
    """Configura una nueva linea productiva."""

    global modelo, ultimo_resultado

    nuevo = {
        "estaciones": estaciones,
        "operarios": operarios,
        "horas": horas,
        "llegada": llegada,
        "modo_operarios": modo_operarios
    }

    validar(nuevo)

    modelo = deepcopy(nuevo)
    ultimo_resultado = None

    return deepcopy(modelo)


@mcp.tool()
def consultar_modelo() -> dict:
    """Consulta la configuracion productiva actual."""

    return deepcopy(modelo)


@mcp.tool()
def asignar_operarios(
    cantidad: int,
    estacion: int = 0
) -> dict:
    """Asigna operarios compartidos o a una estacion.
    Estacion 0 significa operarios compartidos.
    """

    global modelo, ultimo_resultado

    nuevo = deepcopy(modelo)

    if estacion == 0:

        nuevo["operarios"] = cantidad
        nuevo["modo_operarios"] = "compartidos"

    else:

        if not 1 <= estacion <= len(nuevo["estaciones"]):
            raise ValueError("La estacion no existe")

        nuevo["modo_operarios"] = "asignados"

        for s in nuevo["estaciones"]:
            s.setdefault("operarios", 1)

        nuevo["estaciones"][estacion - 1]["operarios"] = cantidad

        nuevo["operarios"] = sum(
            s["operarios"] for s in nuevo["estaciones"]
        )

    validar(nuevo)

    modelo = nuevo
    ultimo_resultado = None

    return deepcopy(modelo)


@mcp.tool()
def ejecutar_simulacion() -> dict:
    """Ejecuta la simulacion real mediante SimPy."""

    global ultimo_resultado

    ultimo_resultado = simular(modelo)

    return {
        k: v for k, v in ultimo_resultado.items()
        if k != "eventos"
    }


@mcp.tool()
def comparar_escenarios() -> list:
    """Compara el escenario inicial y dos alternativas."""

    escenarios = comparar(modelo)

    for escenario in escenarios:
        escenario["resultado"].pop("eventos", None)

    return escenarios


@mcp.tool()
def consultar_resultados() -> dict:
    """Consulta los indicadores de la ultima simulacion."""

    if ultimo_resultado is None:
        return {
            "mensaje": "Primero ejecuta una simulacion"
        }

    return {
        k: v for k, v in ultimo_resultado.items()
        if k != "eventos"
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
