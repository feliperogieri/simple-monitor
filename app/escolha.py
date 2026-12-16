import unicodedata

class EscolhaInvalida(Exception):
    """Erro com mensagem pensada para ser lida pela pessoa."""


def normalizar(texto):
    """'  Placa de Vídeo ' -> 'placa de video' (sem acentos, minúsculas, sem espaços sobrando)."""
    sem_acento = unicodedata.normalize("NFD", texto)
    sem_acento = "".join(c for c in sem_acento if unicodedata.category(c) != "Mn")
    return " ".join(sem_acento.lower().split())


def listar(opcoes):
    return ", ".join(f"{i}) {nome}" for i, nome in enumerate(opcoes, start=1))


def escolher(digitado, opcoes):
    """Devolve UM nome da lista 'opcoes' ou levanta EscolhaInvalida."""
    if not opcoes:
        raise EscolhaInvalida("Nenhuma opção foi encontrada neste PC.")

    texto = normalizar(digitado)
    if not texto:
        raise EscolhaInvalida(f"Nada foi digitado. Opções: {listar(opcoes)}")

    # 1) número da lista
    if texto.isdigit():
        posicao = int(texto)
        if 1 <= posicao <= len(opcoes):
            return opcoes[posicao - 1]
        raise EscolhaInvalida(f"O número {posicao} não existe. Opções: {listar(opcoes)}")

    # 2) nome igual (ignorando maiúsculas e acentos)
    for nome in opcoes:
        if normalizar(nome) == texto:
            return nome

    # 3) nome que contém o que foi digitado, sem importar espaços ("rtx3060" acha "RTX 3060")
    compacto = texto.replace(" ", "")
    achados = [n for n in opcoes if compacto in normalizar(n).replace(" ", "")]
    if len(achados) == 1:
        return achados[0]
    if len(achados) > 1:
        raise EscolhaInvalida(f'"{digitado.strip()}" combina com várias opções, seja mais específico: {listar(achados)}')
    raise EscolhaInvalida(f'Nenhuma opção combina com "{digitado.strip()}". Opções: {listar(opcoes)}')


def perguntar(pergunta, opcoes, ler=input, mostrar=print):
    """Repete a pergunta até a pessoa acertar. 'ler' e 'mostrar' existem para facilitar os testes."""
    mostrar(pergunta)
    mostrar("  " + listar(opcoes))
    while True:
        try:
            return escolher(ler("Sua escolha: "), opcoes)
        except EscolhaInvalida as erro:
            mostrar(erro)


def descobrir(pc):
    """Peças do PC com os sensores agrupados por tipo, sem depender de nenhum nome."""
    pecas = []
    for hw in pc.Hardware:
        hw.Update()
        sensores = list(hw.Sensors)
        for sub in hw.SubHardware:
            sub.Update()
            sensores += list(sub.Sensors)
        grupos = {}
        for s in sensores:
            if s.Value is not None:
                grupos.setdefault(str(s.SensorType), []).append(
                    {"nome": str(s.Name), "valor": round(float(s.Value), 1)})
        pecas.append({"tipo": str(hw.HardwareType), "nome": str(hw.Name), "sensores": grupos})
    return pecas


def nomes_das_pecas(pecas, prefixo):
    """Ex.: nomes_das_pecas(pecas, 'Gpu') -> ['NVIDIA RTX 3060', 'Intel UHD']."""
    return [p["nome"] for p in pecas if p["tipo"].startswith(prefixo)]


if __name__ == "__main__":  # exemplo completo, no PC real
    from app.sensores import abrir
    import time
    pc = abrir()
    descobrir(pc)
    time.sleep(1)
    pecas = descobrir(pc)
    gpus = nomes_das_pecas(pecas, "Gpu")
    if len(gpus) == 1:
        gpu = gpus[0]
    else:
        gpu = perguntar("Qual é a sua placa de vídeo principal?", gpus)
    print("Usando:", gpu)
    pc.Close()