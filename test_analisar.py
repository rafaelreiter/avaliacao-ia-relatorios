import unittest

from analisar import carregar, resumir, validar


class TestEvidencias(unittest.TestCase):
    def setUp(self):
        self.rows = carregar()

    def test_recontagem_independe_da_ordem(self):
        self.rows.reverse()
        validar(self.rows)
        self.assertEqual(resumir(self.rows), {
            "cenarios": 10, "saidas": 30, "json_valido": 30,
            "criterio_primario_atendido": 0,
        })

    def test_duplicata_com_mesmo_total(self):
        self.rows[0]["rodada"] = 2
        with self.assertRaisesRegex(ValueError, "Ausentes"):
            validar(self.rows)

    def test_execucao_ausente(self):
        with self.assertRaises(ValueError):
            validar(self.rows[:-1])

    def test_texto_nao_substitui_booleano(self):
        self.rows[0]["avaliacao"]["json_valido"] = "false"
        with self.assertRaisesRegex(ValueError, "Indicador"):
            validar(self.rows)

    def test_criterio_exige_caminhos_e_valores_na_mesma_resposta(self):
        for r, flags in zip(self.rows, [(True, False), (False, True), (True, True)]):
            a = r["avaliacao"]
            a["cobertura_completa"], a["valores_estruturados_corretos"] = flags
        self.assertEqual(resumir(self.rows[:3])["criterio_primario_atendido"], 1)


if __name__ == "__main__":
    unittest.main()
