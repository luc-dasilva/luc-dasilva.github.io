"""Gera as imagens do app a partir do hexágono do site, em vetor:
- ícones img/app/icon-192, -512, -1024.png e apple-touch-icon.png (180);
- iPhone: img/app/ios-LARGxALT.png e as linhas <link
  rel="apple-touch-startup-image"> de theming/app-launch.html.

Uso (só ao mudar o desenho, as cores ou a lista de aparelhos):
    python theming/app_assets.py
Não usa bibliotecas externas. A abertura precisa bater com a de app-launch.html:
fundo #0C0C0C, hexágono no centro, largura min(30% da tela, 130).
"""
import os
import struct
import zlib

FUNDO = (0x0C, 0x0C, 0x0C)
AZUL = (0x3A, 0x96, 0xDD)

# Anel hexagonal (mesmas coordenadas do favicon, num quadrado de 500, e do SVG
# de app-launch.html): contorno de fora e de dentro.
CAIXA = (91.0, 65.3, 318.0, 369.4)  # x, y, largura, altura
HEXAGONO = [
    [(250, 65.3), (409, 157.1), (409, 342.9), (250, 434.7), (91, 342.9), (91, 157.1)],
    [(250, 74.5), (401, 162), (401, 338), (250, 425.5), (99, 338), (99, 162)],
]

# iPhones em retrato: largura e altura em pontos, densidade
APARELHOS = [
    (320, 568, 2), (375, 667, 2), (414, 736, 3), (375, 812, 3), (414, 896, 2),
    (414, 896, 3), (390, 844, 3), (428, 926, 3), (393, 852, 3), (430, 932, 3),
    (402, 874, 3), (420, 912, 3), (440, 956, 3),
]

SUB = 4  # linhas de amostragem por pixel (suaviza as bordas)


def cobertura(linha, poligonos, largura):
    """Fração coberta de cada pixel da linha (regra par-ímpar: faz o anel)."""
    soma = [0.0] * largura
    for s in range(SUB):
        y = linha + (s + 0.5) / SUB
        xs = sorted(
            x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            for pol in poligonos
            for (x1, y1), (x2, y2) in zip(pol, pol[1:] + pol[:1])
            if (y1 <= y < y2) or (y2 <= y < y1)
        )
        for a, b in zip(xs[::2], xs[1::2]):
            for p in range(int(a), min(int(b) + 1, largura)):
                parte = min(b, p + 1) - max(a, p)
                if parte > 0:
                    soma[p] += parte / SUB
    return soma


def png(caminho, largura, altura, linhas):
    def bloco(tipo, dados):
        corpo = tipo + dados
        return struct.pack(">I", len(dados)) + corpo + struct.pack(">I", zlib.crc32(corpo))

    cru = b"".join(b"\x00" + linha for linha in linhas)
    with open(caminho, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n"
                + bloco(b"IHDR", struct.pack(">IIBBBBB", largura, altura, 8, 2, 0, 0, 0))
                + bloco(b"IDAT", zlib.compress(cru, 9))
                + bloco(b"IEND", b""))


def desenho(largura, altura, escala, ox, oy, origem):
    """Linhas RGB com o hexágono sobre o fundo; (ox, oy) recebe `origem`."""
    pols = [[(ox + (x - origem[0]) * escala, oy + (y - origem[1]) * escala) for x, y in p]
            for p in HEXAGONO]
    topo = min(y for p in pols for _, y in p)
    base = max(y for p in pols for _, y in p)
    liso = bytes(FUNDO) * largura
    linhas = []
    for j in range(altura):
        if j + 1 <= topo or j >= base:
            linhas.append(liso)
            continue
        linhas.append(bytes(
            round(f + (a - f) * min(k, 1.0))
            for k in cobertura(j, pols, largura) for f, a in zip(FUNDO, AZUL)
        ))
    return linhas


def gerar_icones(pasta):
    """Ícones quadrados com o enquadramento do favicon (cabe na área segura dos
    ícones "maskable" do Android)."""
    for nome, lado in (("icon-192", 192), ("icon-512", 512), ("icon-1024", 1024),
                       ("apple-touch-icon", 180)):
        png(os.path.join(pasta, nome + ".png"), lado, lado,
            desenho(lado, lado, lado / 500, 0, 0, (0, 0)))


def gerar_iphone(pasta):
    links = []
    for w, h, r in APARELHOS:
        largura, altura = w * r, h * r
        escala = min(0.30 * w, 130) * r / CAIXA[2]
        ox = (largura - CAIXA[2] * escala) / 2
        oy = (altura - CAIXA[3] * escala) / 2
        nome = f"ios-{largura}x{altura}.png"
        png(os.path.join(pasta, nome), largura, altura,
            desenho(largura, altura, escala, ox, oy, CAIXA[:2]))
        links.append(
            f'<link rel="apple-touch-startup-image" href="/img/app/{nome}" '
            f'media="(device-width: {w}px) and (device-height: {h}px) and '
            f'(-webkit-device-pixel-ratio: {r}) and (orientation: portrait)">'
        )
    return links


if __name__ == "__main__":
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    pasta = os.path.join(raiz, "img", "app")
    os.makedirs(pasta, exist_ok=True)
    gerar_icones(pasta)
    links = gerar_iphone(pasta)
    destino = os.path.join(raiz, "theming", "app-launch.html")
    texto = open(destino, "rb").read().decode("utf-8")
    ini, fim = "<!--ios-inicio-->", "<!--ios-fim-->"
    a, b = texto.index(ini) + len(ini), texto.index(fim)
    quebra = "\r\n" if "\r\n" in texto else "\n"
    texto = texto[:a] + quebra + quebra.join(links) + quebra + texto[b:]
    open(destino, "wb").write(texto.encode("utf-8"))
    print(f"4 ícones e {len(links)} imagens do iPhone geradas")
