
import simpy
import copy
from statistics import mean


DEFAULT = {
    'estaciones': [
        {'nombre': 'Preparación', 'tiempo': 4},
        {'nombre': 'Ensamblaje', 'tiempo': 6},
        {'nombre': 'Inspección', 'tiempo': 5}
    ],
    'operarios': 2,
    'horas': 8,
    'llegada': 4,
    'modo_operarios': 'compartidos'
}


def validar(m):

    assert 1 <= len(m['estaciones']) <= 6, \
        'Entre 1 y 6 estaciones'

    assert 1 <= int(m['operarios']) <= 30 \
        and int(m['operarios']) == float(m['operarios']), \
        'Operarios inválidos'

    assert 0 < float(m['horas']) <= 24 \
        and .1 <= float(m['llegada']) <= 1440, \
        'Horizonte o llegada inválidos'

    assert all(
        .1 <= float(s['tiempo']) <= 1440
        and str(s['nombre']).strip()
        for s in m['estaciones']
    ), 'Estaciones inválidas'

    modo = m.get('modo_operarios', 'compartidos')

    assert modo in ['compartidos', 'asignados'], \
        'Modalidad de operarios inválida'

    if modo == 'asignados':

        asignacion = [
            s.get('operarios', 1)
            for s in m['estaciones']
        ]

        assert all(
            float(v) == int(v) and int(v) >= 1
            for v in asignacion
        ), 'Cada estación necesita al menos un operario'

        assert sum(map(int, asignacion)) == int(m['operarios']), \
            'La asignación debe coincidir con el total de operarios'


def simular(m):

    validar(m)

    env = simpy.Environment()

    h = float(m['horas']) * 60
    n = int(m['operarios'])

    modo = m.get('modo_operarios', 'compartidos')

    estaciones = m['estaciones']

    stations = [
        simpy.Resource(env, capacity=1)
        for s in estaciones
    ]

    if modo == 'compartidos':

        ops = simpy.Resource(env, capacity=n)

        recursos = [
            ops for s in estaciones
        ]

    else:

        recursos = [
            simpy.Resource(
                env,
                capacity=int(s.get('operarios', 1))
            )
            for s in estaciones
        ]

    busy = [0.0] * len(stations)
    waits = [[] for s in stations]

    events = []
    done = []
    arrived = 0

    def log(i, j, state):

        events.append([
            round(env.now, 3),
            i,
            j,
            state
        ])

    def product(i):

        start = env.now

        for j, (s, r) in enumerate(
            zip(estaciones, stations)
        ):

            t = env.now

            log(i, j, 'espera')

            with r.request() as req:

                yield req

                with recursos[j].request() as op:

                    yield op

                    waits[j].append(env.now - t)

                    log(i, j, 'proceso')

                    d = float(s['tiempo'])

                    busy[j] += max(
                        0, min(d, h - env.now)
                    )

                    yield env.timeout(d)

                    log(i, j, 'salida')

        done.append(env.now - start)

        log(i, -1, 'terminado')

    def arrivals():

        nonlocal arrived

        while env.now < h:

            arrived += 1

            env.process(product(arrived))

            yield env.timeout(
                float(m['llegada'])
            )

    env.process(arrivals())

    env.run(until=h + 1e-8)

    todas_esperas = [
        v for a in waits for v in a
    ]

    return {

        'produccion': len(done),

        'llegadas': arrived,

        'pendientes': arrived - len(done),

        'productividad': round(
            len(done) * 60 / h, 2
        ),

        'espera': round(
            mean(todas_esperas)
            if todas_esperas else 0, 2
        ),

        'permanencia': round(
            mean(done) if done else 0, 2
        ),

        'utilizacion_operarios': round(
            sum(busy) / h / n * 100, 2
        ),

        'modo_operarios': modo,

        'estaciones': [

            {
                'nombre': s['nombre'],

                'utilizacion': round(
                    b / h * 100, 2
                ),

                'espera': round(
                    mean(w) if w else 0, 2
                ),

                'operarios_asignados': (
                    int(s.get('operarios', 1))
                    if modo == 'asignados'
                    else None
                )
            }

            for s, b, w in zip(
                estaciones, busy, waits
            )
        ],

        'eventos': events,

        'prediccion_5_jornadas': len(done) * 5

    }


def comparar(m):

    validar(m)

    a = copy.deepcopy(m)
    b = copy.deepcopy(m)

    cuello = max(
        range(len(m['estaciones'])),
        key=lambda j: float(
            m['estaciones'][j]['tiempo']
        )
    )

    if int(m['operarios']) < 30:

        a['operarios'] = int(m['operarios']) + 1

        b['operarios'] = int(m['operarios']) + 1

        if m.get('modo_operarios') == 'asignados':

            for modelo in [a, b]:

                estacion = modelo['estaciones'][cuello]

                estacion['operarios'] = (
                    int(estacion.get('operarios', 1)) + 1
                )

        nombre_a = 'Más operarios'

    else:

        nombre_a = 'Personal al límite permitido'

    s = b['estaciones'][cuello]

    s['tiempo'] = max(
        .1,
        float(s['tiempo']) * .8
    )

    return [

        {
            'nombre': nombre,
            'modelo': modelo,
            'resultado': simular(modelo)
        }

        for nombre, modelo in [

            ('Inicial', m),

            (nombre_a, a),

            ('Mejora de estación', b)

        ]
    ]
