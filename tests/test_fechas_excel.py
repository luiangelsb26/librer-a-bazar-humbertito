"""Regresiones de fechas de importación. No cambia registros ni conecta a la BD."""
import unittest
from datetime import date, datetime
from backend.operaciones import _fecha_excel

class FechasExcelTests(unittest.TestCase):
    def test_iso_con_mes_y_dia_ambiguos(self):
        self.assertEqual(_fecha_excel('2026-11-02'),date(2026,11,2))
    def test_iso_enero(self):
        self.assertEqual(_fecha_excel('2026-01-12'),date(2026,1,12))
    def test_ano_primero_con_barras(self):
        self.assertEqual(_fecha_excel('2026/11/02'),date(2026,11,2))
    def test_iso_con_hora(self):
        self.assertEqual(_fecha_excel('2026-11-02 12:30:00'),date(2026,11,2))
    def test_iso_con_t(self):
        self.assertEqual(_fecha_excel('2026-11-02T12:30:00'),date(2026,11,2))
    def test_formato_peruano(self):
        self.assertEqual(_fecha_excel('02/11/2026'),date(2026,11,2))
    def test_objeto_date(self):
        self.assertEqual(_fecha_excel(date(2026,11,2)),date(2026,11,2))
    def test_objeto_datetime(self):
        self.assertEqual(_fecha_excel(datetime(2026,11,2,12,30)),date(2026,11,2))
    def test_numero_de_serie_excel(self):
        serial=(date(2026,11,2)-date(1899,12,30)).days
        self.assertEqual(_fecha_excel(serial),date(2026,11,2))
    def test_fecha_inexistente(self):
        self.assertIsNone(_fecha_excel('2026-02-30'))
    def test_vacio_y_texto_invalido(self):
        for value in ['',None,'no es una fecha']:
            with self.subTest(value=value):self.assertIsNone(_fecha_excel(value))

if __name__=='__main__':unittest.main()
