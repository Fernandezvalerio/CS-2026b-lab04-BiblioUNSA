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
