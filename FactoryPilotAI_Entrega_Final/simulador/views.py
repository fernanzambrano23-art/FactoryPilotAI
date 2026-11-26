
import json
import re
import copy

from django.http import JsonResponse
from django.shortcuts import render
from .models import Modelo
from .motor import DEFAULT, simular, comparar, validar
from .asistente_ia import interpretar_instruccion


def home(request):
    return render(request, 'index.html')


def api(request):

    if request.method != 'POST':
        return JsonResponse(
            {'error': 'Use POST'},
            status=405
        )

    try:

        d = json.loads(request.body)

        a = d['accion']

        m = copy.deepcopy(
            d.get('modelo', DEFAULT)
        )

        m.setdefault(
            'modo_operarios',
            'compartidos'
        )

        # EJECUTAR SIMULACION

        if a == 'simular':
            return JsonResponse(simular(m))

        # COMPARAR ESCENARIOS

        if a == 'comparar':
            return JsonResponse({
                'escenarios': comparar(m)
            })

        # GUARDAR MODELO

        if a == 'guardar':

            validar(m)

            nombre = str(
                d.get('nombre', '')
            ).strip()

            if not nombre:
                raise ValueError(
                    'Ingrese un nombre para el modelo'
                )

            Modelo.objects.update_or_create(
                nombre=nombre,
                defaults={'datos': m}
            )

            return JsonResponse({
                'ok': True
            })

        # CONSULTAR MODELOS GUARDADOS

        if a == 'listar':

            return JsonResponse({
                'modelos': list(
                    Modelo.objects.values(
                        'nombre',
                        'datos'
                    )
                )
            })

        # ASISTENTE DE COMANDOS

        if a == 'asistente':

            
            t = d.get('texto', '').lower().strip()

            origen = 'Asistente local por reglas'

            if not t:
                raise ValueError('Ingrese una instrucción')

            try:
                comando_ia = interpretar_instruccion(t, m)
                print("COMANDO GENERADO POR OLLAMA:", comando_ia)

                if comando_ia:
                    t = comando_ia.lower().strip()
                    origen = 'Inteligencia artificial Ollama'

            except Exception:
                origen = 'Asistente por reglas (IA no disponible)'


            numeros = {
                'uno': '1',
                'una': '1',
                'dos': '2',
                'tres': '3',
                'cuatro': '4',
                'cinco': '5',
                'seis': '6',
                'siete': '7',
                'ocho': '8',
                'nueve': '9',
                'diez': '10'
            }

            for palabra, numero in numeros.items():
                t = re.sub(
                    r'\b' + palabra + r'\b',
                    numero,
                    t
                )

            t = t.replace('disimula', 'simula')



            cambios = []

            if not t:
                raise ValueError(
                    'Escribe o pronuncia una instrucción'
                )

            # MODALIDAD COMPARTIDA

            if 'compartidos' in t:

                m['modo_operarios'] = 'compartidos'

                cambios.append(
                    'Operarios compartidos activados'
                )

            # MODALIDAD ASIGNADA

            if 'asignados' in t or 'por estación' in t:

                m['modo_operarios'] = 'asignados'

                for estacion in m['estaciones']:

                    estacion.setdefault(
                        'operarios', 1
                    )

                m['operarios'] = sum(
                    int(s['operarios'])
                    for s in m['estaciones']
                )

                cambios.append(
                    'Asignación por estación activada'
                )

            # ASIGNAR OPERARIOS A UNA ESTACION

            match = re.search(
                r'(\d+)\s*operarios?\s*'
                r'(?:a|en|para)\s*'
                r'(?:la\s*)?estaci[oó]n\s*(\d+)',
                t
            )

            if match:

                cantidad = int(match[1])
                indice = int(match[2]) - 1

                if not 0 <= indice < len(m['estaciones']):
                    raise ValueError(
                        'La estación indicada no existe'
                    )

                if cantidad < 1:
                    raise ValueError(
                        'Se necesita al menos un operario'
                    )

                m['modo_operarios'] = 'asignados'

                for estacion in m['estaciones']:

                    estacion.setdefault(
                        'operarios', 1
                    )

                m['estaciones'][indice]['operarios'] = cantidad

                m['operarios'] = sum(
                    int(s['operarios'])
                    for s in m['estaciones']
                )

                cambios.append(
                    f'{cantidad} operarios asignados '
                    f'a la estación {indice + 1}'
                )

            else:

                match = re.search(
                    r'(\d+)\s*operarios?',
                    t
                )

                if match:

                    m['operarios'] = int(match[1])

                    m['modo_operarios'] = 'compartidos'

                    cambios.append(
                        f"{m['operarios']} operarios compartidos"
                    )

            # CAMBIAR DURACION DE LA JORNADA

            match = re.search(
                r'(\d+(?:[.,]\d+)?)\s*horas?',
                t
            )

            if match:

                m['horas'] = float(
                    match[1].replace(',', '.')
                )

                cambios.append(
                    f"Jornada de {m['horas']} horas"
                )

            # CAMBIAR TIEMPO DE PROCESAMIENTO

            match = re.search(
                r'estaci[oó]n\s*(\d+).*?'
                r'(\d+(?:[.,]\d+)?)\s*min',
                t
            )

            if match:

                indice = int(match[1]) - 1

                if not 0 <= indice < len(m['estaciones']):
                    raise ValueError(
                        'La estación indicada no existe'
                    )

                tiempo = float(
                    match[2].replace(',', '.')
                )

                m['estaciones'][indice]['tiempo'] = tiempo

                cambios.append(
                    f'Estación {indice + 1}: '
                    f'{tiempo} minutos'
                )

            # CAMBIAR INTERVALO DE LLEGADAS

            match = re.search(
                r'llegadas?\s*cada\s*'
                r'(\d+(?:[.,]\d+)?)\s*min',
                t
            )

            if match:

                m['llegada'] = float(
                    match[1].replace(',', '.')
                )

                cambios.append(
                    f"Llegada cada {m['llegada']} minutos"
                )

            validar(m)

            mensaje = (
                '. '.join(cambios)
                if cambios
                else 'Orden no reconocida'
            )

            out = {
                'modelo': m,
                'mensaje': mensaje
            }

            # COMPARACION AUTOMATICA

            if 'compar' in t:

                out['escenarios'] = comparar(m)

                out['mensaje'] = (
                    '. '.join(
                        cambios + ['Comparación calculada']
                    )
                )

            # SIMULACION AUTOMATICA

            elif 'simul' in t or 'producci' in t:

                resultado = simular(m)

                out['resultado'] = resultado

                out['mensaje'] = '. '.join(

                    cambios + [

                        'Simulación completada',

                        f"Producción: "
                        f"{resultado['produccion']} unidades",

                        f"Espera media: "
                        f"{resultado['espera']} minutos",

                        f"Pendientes: "
                        f"{resultado['pendientes']} unidades"
                    ]

                )

            
            out['mensaje'] = (
                origen + ': ' + out['mensaje']
            )

            return JsonResponse(out)


        raise ValueError('Acción desconocida')

    except Exception as e:

        return JsonResponse(
            {'error': str(e)},
            status=400
        )
