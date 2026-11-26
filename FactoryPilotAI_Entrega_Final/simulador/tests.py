from django.test import SimpleTestCase
from .motor import simular,comparar,DEFAULT
class MotorTests(SimpleTestCase):
    def test_capacidad(self):
        r=simular({'estaciones':[{'nombre':'Prueba','tiempo':5}],'operarios':1,'horas':1,'llegada':5})
        self.assertEqual(r['produccion'],12)
    def test_balance(self):
        r=simular(DEFAULT); self.assertEqual(r['llegadas'],r['produccion']+r['pendientes']); self.assertLessEqual(r['utilizacion_operarios'],100)
    def test_comparacion(self): self.assertEqual(len(comparar(DEFAULT)),3)
