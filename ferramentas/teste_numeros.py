import copy, json, tempfile, unittest
from pathlib import Path
from unittest import mock
from xml.dom import minidom

import numeros

SEMANAS = [{"contributionDays": [{"contributionCount": 2}, {"contributionCount": 3}]},
           {"contributionDays": [{"contributionCount": 0}]}]


def linguas(**kw):
    return {"edges": [{"size": v, "node": {"name": k}} for k, v in kw.items()]}


RESPOSTA = {"data": {"user": {
    "contributionsCollection": {"contributionCalendar": {"totalContributions": 5, "weeks": SEMANAS}},
    "repositories": {"totalCount": 3, "nodes": [
        {"name": "a", "languages": linguas(Python=300, HTML=50)},
        {"name": "b", "languages": linguas(HTML=50)},
        {"name": "DaniloFaarias", "languages": linguas(Python=9999)}]}}}}


class Numeros(unittest.TestCase):
    def test_resume_e_ignora_o_repositorio_do_perfil(self):
        d = numeros.resumir(RESPOSTA)
        self.assertEqual((d["contribuicoes"], d["repositorios"]), (5, 3))
        self.assertEqual(d["semanas"], [5, 0])
        self.assertEqual(d["linguagens"], [("Python", 0.75), ("HTML", 0.25)])

    def test_resposta_com_erro_ou_usuario_nulo_falha(self):
        for ruim in ({"errors": [{"message": "x"}], "data": None}, {"data": {"user": None}}, {"message": "Bad credentials"}):
            with self.assertRaises(numeros.FalhaNaConsulta):
                numeros.resumir(ruim)

    def test_svg_valido_mesmo_sem_dados_e_com_nome_estranho(self):
        for linguagens in ([], [("C<&>", 1.0)]):
            d = {"contribuicoes": 0, "repositorios": 0, "semanas": [0, 0], "linguagens": linguagens}
            for svg in (numeros.svg_atividade(d), numeros.svg_linguagens(d)):
                minidom.parseString(svg.encode())

    def test_muitas_linguagens_viram_outras(self):
        r = copy.deepcopy(RESPOSTA)
        r["data"]["user"]["repositories"]["nodes"] = [{"name": "a", "languages": linguas(A=6, B=5, C=4, D=3, E=2, F=1)}]
        nomes = [n for n, _ in numeros.resumir(r)["linguagens"]]
        self.assertEqual(nomes, ["A", "B", "C", "D", "Outras"])

    def test_falha_mantem_a_ultima_imagem(self):
        with tempfile.TemporaryDirectory() as t:
            alvo = Path(t) / "atividade.svg"
            alvo.write_text("boa", encoding="utf-8")
            with mock.patch.object(numeros, "consultar", side_effect=numeros.FalhaNaConsulta("fora do ar")):
                self.assertEqual(numeros.principal(Path(t)), 1)
            self.assertEqual(alvo.read_text(encoding="utf-8"), "boa")


if __name__ == "__main__":
    unittest.main()
