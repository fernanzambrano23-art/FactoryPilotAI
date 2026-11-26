
import json
import urllib.request

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODELO_IA = "qwen2.5:1.5b"


def interpretar_instruccion(texto, modelo):

    prompt = """
Eres un traductor de comandos para un simulador industrial.

Convierte solamente la instruccion del usuario.
No ejecutes acciones adicionales.
No inventes numeros.
No agregues comparaciones si no se solicitan.
No cambies la modalidad si no se solicita.

Ejemplos:

Usuario: Necesito tres trabajadores
Respuesta: {"comando":"Asigna 3 operarios"}

Usuario: Necesito cinco trabajadores y simula 6 horas
Respuesta: {"comando":"Asigna 5 operarios y simula 6 horas"}

Usuario: Quiero simular ocho horas
Respuesta: {"comando":"Simula 8 horas"}

Usuario: Reduce ensamblaje a cinco minutos
Respuesta: {"comando":"Estacion 2 a 5 minutos"}

Usuario: Compara las alternativas
Respuesta: {"comando":"Compara escenarios"}

Devuelve solamente un objeto JSON.
Si no comprendes la orden, devuelve {"comando":""}.

Instruccion del usuario:
""" + json.dumps(texto, ensure_ascii=False)

    datos = {
        "model": MODELO_IA,
        "prompt": prompt,
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0,
            "num_predict": 128,
            "num_ctx": 2048
        }
    }

    solicitud = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(datos).encode("utf-8"),
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    with urllib.request.urlopen(
        solicitud, timeout=120
    ) as respuesta:

        resultado = json.loads(
            respuesta.read().decode("utf-8")
        )

    contenido = json.loads(resultado["response"])

    comando = contenido.get("comando", "")

    if not isinstance(comando, str):
        raise ValueError("Respuesta de IA invalida")

    return comando.strip()
