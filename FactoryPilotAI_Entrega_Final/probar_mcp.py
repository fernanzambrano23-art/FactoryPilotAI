
import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    servidor = StdioServerParameters(
        command=sys.executable,
        args=["mcp_server.py"]
    )

    async with stdio_client(servidor) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            print("CONEXION MCP EXITOSA")

            herramientas = await session.list_tools()

            print("\nHERRAMIENTAS DISPONIBLES:")

            for herramienta in herramientas.tools:
                print("-", herramienta.name)

            configuracion = await session.call_tool(
                "configurar_modelo",
                arguments={
                    "estaciones": [
                        {"nombre": "Preparacion", "tiempo": 4},
                        {"nombre": "Ensamblaje", "tiempo": 6},
                        {"nombre": "Inspeccion", "tiempo": 5}
                    ],
                    "operarios": 3,
                    "horas": 8,
                    "llegada": 4
                }
            )

            if configuracion.isError:
                raise RuntimeError(str(configuracion.content))

            print("\nMODELO CONFIGURADO CORRECTAMENTE")

            resultado = await session.call_tool(
                "ejecutar_simulacion",
                arguments={}
            )

            if resultado.isError:
                raise RuntimeError(str(resultado.content))

            print("\nRESULTADOS DE SIMULACION:")

            for contenido in resultado.content:
                if contenido.type == "text":
                    print(contenido.text)

            print("\nPRUEBA MCP COMPLETADA")


if __name__ == "__main__":
    asyncio.run(main())
