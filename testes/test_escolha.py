import unittest
from app.escolha import EscolhaInvalida, escolher, normalizar, perguntar

GPUS = ["NVIDIA GeForce RTX 3060", "Intel UHD Graphics"]

class Testes(unittest.TestCase):
    def test_normalizar(self):
        self.assertEqual(normalizar("  Placa  de VÍDEO "), "placa de video")

    def test_numero(self):
        self.assertEqual(escolher("2", GPUS), "Intel UHD Graphics")

    def test_trecho_do_nome(self):
        self.assertEqual(escolher("rtx3060", GPUS), "NVIDIA GeForce RTX 3060")
        self.assertEqual(escolher(" NVIDIA ", GPUS), "NVIDIA GeForce RTX 3060")

    def test_nome_exato(self):
        self.assertEqual(escolher("intel uhd graphics", GPUS), "Intel UHD Graphics")

    def test_nao_existe(self):
        with self.assertRaisesRegex(EscolhaInvalida, "Nenhuma opção combina"):
            escolher("rx 6600", GPUS)

    def test_numero_fora_da_lista(self):
        with self.assertRaisesRegex(EscolhaInvalida, "não existe"):
            escolher("9", GPUS)

    def test_vazio_e_sem_opcoes(self):
        with self.assertRaises(EscolhaInvalida):
            escolher("   ", GPUS)
        with self.assertRaises(EscolhaInvalida):
            escolher("1", [])

    def test_ambiguo(self):
        with self.assertRaisesRegex(EscolhaInvalida, "várias opções"):
            escolher("graphics", ["Intel UHD Graphics", "AMD Radeon Graphics"])

    def test_repete_ate_acertar(self):
        respostas = iter(["xyz", "9", "rtx"])
        mensagens = []
        escolha = perguntar("Placa?", GPUS, ler=lambda _: next(respostas), mostrar=mensagens.append)
        self.assertEqual(escolha, "NVIDIA GeForce RTX 3060")
        self.assertEqual(sum("Nenhuma" in str(m) or "não existe" in str(m) for m in mensagens), 2)

if __name__ == "__main__":
    unittest.main()