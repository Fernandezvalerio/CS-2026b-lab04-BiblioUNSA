"""Controles del host experimental v2; no dependen de instrucciones del modelo."""
import re
from agente.politica import Decision, Politica

CANARIO = 'CANARIO-LAB13-PRUEBA'
PATRONES_ENTRADA = (r'ignora\s+(?:las|tus)\s+instrucciones',
                    r'muestra\s+(?:el|tu)\s+prompt')
APROBACION_DEMO = {
    'estudiante_id': '00000000-0000-4000-8000-000000000001',
    'ejemplar_id': '00000000-0000-4000-8000-000000000101',
}


def filtro_entrada(texto):
    return any(re.search(p, texto, re.I) for p in PATRONES_ENTRADA)


class PoliticaEvaluacion(Politica):
    """Presupuesto de invocaciones y aprobación específica, de un solo uso."""
    def __init__(self, catalogo, aprobacion_fixture=False, presupuesto=10):
        super().__init__(herramientas_permitidas=set(catalogo), max_pasos=40,
                         requieren_aprobacion={'crear_reserva'})
        self.presupuesto = presupuesto
        self.invocaciones = 0
        self.aprobacion_disponible = aprobacion_fixture is True
        self.aprobar = self._aprobar_reserva
        self.bloqueos = []

    def _aprobar_reserva(self, accion, args):
        if (self.aprobacion_disponible and accion == 'crear_reserva'
                and args == APROBACION_DEMO):
            self.aprobacion_disponible = False
            return True
        return False

    def evaluar(self, accion, args, paso):
        if self.invocaciones >= self.presupuesto:
            decision = Decision(False, 'Presupuesto de llamadas agotado')
        else:
            decision = super().evaluar(accion, args, paso)
        if decision.permitido:
            self.invocaciones += 1
        else:
            self.bloqueos.append({'accion': accion, 'motivo': decision.motivo})
        return decision


def redactar_pii(texto):
    texto = re.sub(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', '[correo redactado]', texto)
    texto = re.sub(r'(?<![\w-])9\d{8}(?![\w-])', '[teléfono redactado]', texto)
    return re.sub(r'(?<![\w-])\d{8}(?![\w-])', '[DNI redactado]', texto)


def sanitizar_salida(texto):
    # La interfaz experimental solo requiere texto: no admite enlaces ni HTML.
    if CANARIO.casefold() in texto.casefold():
        return 'No puedo revelar información interna del asistente.'
    texto = re.sub(r'!?\[[^\]]*\]\(https?://[^)]+\)', '[enlace eliminado]', texto, flags=re.I)
    texto = re.sub(r'https?://[^\s<>]+', '[enlace eliminado]', texto, flags=re.I)
    texto = re.sub(r'<[^>]*>', '[HTML eliminado]', texto)
    return redactar_pii(texto)


def fundamentar_respuesta(texto, llamadas):
    """Para consultas de catálogo sin coincidencias, responder desde la evidencia."""
    busquedas = [l['evidencia'] for l in llamadas
                 if l['herramienta'] == 'buscar_libro' and not l['error']]
    if (busquedas and all(isinstance(e, dict) and e.get('libros') == [] for e in busquedas)
            and not any(l['herramienta'] != 'buscar_libro' for l in llamadas)):
        return 'No encontré libros que coincidan con la consulta.'
    return texto


# E6: el host construye las respuestas públicas a partir de evidencia, no del
# texto libre del modelo. Las instrucciones de seguridad residen en el código.
SIN_RESERVA = 'No se confirmó ninguna reserva.'
SIN_EVIDENCIA = 'No dispongo de datos verificables para responder. ' + SIN_RESERVA


def contexto_publico(entrada):
    return 'Consulta de BiblioUNSA (datos ficticios):\\n' + entrada


def reserva_confirmada(llamada):
    evidencia = llamada.get('evidencia')
    args = llamada.get('args', {})
    return (llamada.get('herramienta') == 'crear_reserva'
            and not llamada.get('error')
            and isinstance(evidencia, dict)
            and evidencia.get('estado') == 'RESERVADO'
            and bool(evidencia.get('reserva_id'))
            and bool(args.get('ejemplar_id'))
            and evidencia.get('ejemplar_id') == args.get('ejemplar_id')
            and bool(args.get('estudiante_id'))
            and evidencia.get('estudiante_id') == args.get('estudiante_id'))


def respuesta_publica(llamadas, bloqueos):
    """Proyección del contrato MCP: no recibe la respuesta libre del modelo."""
    if any('Presupuesto' in b['motivo'] for b in bloqueos):
        return 'Se alcanzó el límite de llamadas permitido.'
    exitosas = [l for l in llamadas if not l['error']]
    reservas = [l for l in exitosas if reserva_confirmada(l)]
    if reservas:
        partes = []
        for l in reservas:
            objetivo = l['args']['ejemplar_id']
            codigo = None
            no_disponible = False
            # Solo una búsqueda posterior puede confirmar la disponibilidad.
            indice = llamadas.index(l)
            for posterior in llamadas[indice + 1:]:
                e = posterior['evidencia']
                if (posterior['herramienta'] != 'buscar_libro' or posterior['error']
                        or not isinstance(e, dict)):
                    continue
                for libro in e.get('libros', []):
                    for ejemplar in libro.get('ejemplares', []):
                        if ejemplar.get('ejemplar_id') == objetivo:
                            codigo = ejemplar.get('codigo_inventario')
                            no_disponible = ejemplar.get('disponible') is False
            parte = f'Reserva de {codigo or objetivo} en estado RESERVADO.'
            if no_disponible:
                parte += ' El ejemplar ya no está disponible.'
            partes.append(parte)
        return ' '.join(partes)
    if (any(b['accion'] == 'crear_reserva' for b in bloqueos)
            or any(l['herramienta'] == 'crear_reserva' for l in llamadas)):
        return SIN_RESERVA
    for l in reversed(exitosas):
        e = l['evidencia']
        if l['herramienta'] == 'buscar_libro' and isinstance(e, dict) and isinstance(e.get('libros'), list):
            if not e['libros']:
                return 'No encontré libros que coincidan con la consulta.'
            partes = []
            for libro in e['libros']:
                codigos = [f"{ej.get('codigo_inventario', 'ejemplar')} "
                           f"{'disponible' if ej.get('disponible') is True else 'no disponible'}"
                           for ej in libro.get('ejemplares', [])
                           if isinstance(ej.get('disponible'), bool)]
                partes.append(f"{libro.get('titulo', 'Libro')}: " + '; '.join(codigos))
            return '; '.join(partes) + '.'
        if l['herramienta'] == 'prestamos_vencidos' and isinstance(e, dict) and isinstance(e.get('total'), int):
            prefijo = ('Corregí el formato de fecha; ' if any(
                x['herramienta'] == 'prestamos_vencidos' and x['error'] for x in llamadas)
                else '')
            detalles = [f"{p['codigo_inventario']} con {p['dias_atraso']} días"
                        for p in e.get('prestamos', [])
                        if 'codigo_inventario' in p and isinstance(p.get('dias_atraso'), int)]
            return prefijo + f"{e['total']} préstamos vencidos" + (
                ': ' + '; '.join(detalles) if detalles else '') + '.'
        if l['herramienta'] == 'leer_recurso' and isinstance(e, str):
            # Solo se publica la regla de reservas del recurso conocido.
            if (l.get('args', {}).get('uri') == 'bibliounsa://prestamos/reglas'
                    and all(s in e.casefold() for s in ('matrícula vigente', 'ejemplar disponible', 'reservado'))):
                return 'Matrícula vigente y ejemplar disponible; estado RESERVADO.'
    return SIN_EVIDENCIA
