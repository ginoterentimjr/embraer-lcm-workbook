# -*- coding: utf-8 -*-
"""Figuras dos conceitos do workbook (SVG em linha, no tom do bloco). Só desenho: o texto é o do próprio conceito."""

F = 'font-family="Poppins,sans-serif"'
TINTA = "#2A211C"
CINZA = "#6E625A"


def _svg(vb, corpo, rotulo):
    return (f'<figure class="figura"><svg viewBox="{vb}" role="img" aria-label="{rotulo}" '
            f'xmlns="http://www.w3.org/2000/svg">{corpo}</svg></figure>')


def _caixa(x, y, w, h, titulo, sub="", cheia=False, ft=17, fs=13):
    fill = "var(--tom)" if cheia else "#FFFFFF"
    cor_t = "#FFFFFF" if cheia else TINTA
    cor_s = "#FBEEE5" if cheia else CINZA
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="var(--tom)" stroke-width="2"/>'
    o += f'<text x="{x + w / 2}" y="{y + (h / 2 if not sub else h / 2 - 8)}" text-anchor="middle" dominant-baseline="middle" {F} font-size="{ft}" font-weight="700" fill="{cor_t}">{titulo}</text>'
    if sub:
        o += f'<text x="{x + w / 2}" y="{y + h / 2 + 16}" text-anchor="middle" dominant-baseline="middle" {F} font-size="{fs}" fill="{cor_s}">{sub}</text>'
    return o


def _seta(x1, y1, x2, y2):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="var(--tom)" stroke-width="2.5"/>'
            f'<polygon points="{x2},{y2} {x2 - 10},{y2 - 6} {x2 - 10},{y2 + 6}" fill="var(--tom)"/>')


def motor():
    c = ""
    xs = [20, 240, 460]
    nomes = [("Insights", "entender"), ("Opções", "escolher"), ("Experimentos", "testar")]
    for i, (x, (t, s)) in enumerate(zip(xs, nomes)):
        c += _caixa(x, 30, 180, 78, t, s, cheia=(i == 2))
        if i < 2:
            c += _seta(x + 186, 69, x + 234, 69)
    c += '<path d="M550 112 C550 170 110 170 110 116" fill="none" stroke="var(--tom)" stroke-width="2.5" stroke-dasharray="6 6"/>'
    c += '<polygon points="110,112 104,124 116,124" fill="var(--tom)"/>'
    c += f'<text x="330" y="168" text-anchor="middle" {F} font-size="13" fill="{CINZA}">a revisão de cada experimento gera novos insights</text>'
    return _svg("0 0 660 180", c, "Motor Lean Change: insights, opções e experimentos, em ciclo")


def contact_bearing_navigate():
    c = '<path d="M30 120 C160 40 260 150 330 90 S520 30 630 70" fill="none" stroke="var(--tom)" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>'
    pts = [(90, 86, "Contact", "entender o problema"), (330, 90, "Bearing", "definir a direção"), (570, 52, "Navigate", "experimentar e ajustar")]
    for i, (x, y, t, s) in enumerate(pts):
        c += f'<circle cx="{x}" cy="{y}" r="22" fill="var(--tom)"/><text x="{x}" y="{y + 1}" text-anchor="middle" dominant-baseline="middle" {F} font-size="16" font-weight="700" fill="#fff">{i + 1}</text>'
        c += f'<text x="{x}" y="{y + 48}" text-anchor="middle" {F} font-size="17" font-weight="700" fill="{TINTA}">{t}</text>'
        c += f'<text x="{x}" y="{y + 68}" text-anchor="middle" {F} font-size="13" fill="{CINZA}">{s}</text>'
    c += f'<rect x="268" y="176" width="124" height="26" rx="13" fill="var(--tom)"/><text x="330" y="190" text-anchor="middle" dominant-baseline="middle" {F} font-size="12" font-weight="700" fill="#fff">TELA DA MUDANÇA</text>'
    return _svg("0 0 660 215", c, "Contact, Bearing e Navigate como um caminho em três paradas")


def campo_de_forcas():
    c = f'<line x1="330" y1="20" x2="330" y2="200" stroke="{TINTA}" stroke-width="3"/>'
    c += f'<text x="330" y="222" text-anchor="middle" {F} font-size="13" font-weight="700" fill="{TINTA}">EQUILÍBRIO ATUAL</text>'
    for i, w in enumerate([150, 110, 180]):
        y = 50 + i * 55
        c += f'<line x1="{320 - w}" y1="{y}" x2="318" y2="{y}" stroke="var(--tom)" stroke-width="10" stroke-linecap="round"/><polygon points="326,{y} 310,{y - 12} 310,{y + 12}" fill="var(--tom)"/>'
    for i, w in enumerate([120, 170, 90]):
        y = 50 + i * 55
        c += f'<line x1="{340 + w}" y1="{y}" x2="342" y2="{y}" stroke="{CINZA}" stroke-width="10" stroke-linecap="round"/><polygon points="334,{y} 350,{y - 12} 350,{y + 12}" fill="{CINZA}"/>'
    c += f'<text x="20" y="22" {F} font-size="14" font-weight="700" fill="var(--tom)">Forças que empurram</text>'
    c += f'<text x="640" y="22" text-anchor="end" {F} font-size="14" font-weight="700" fill="{CINZA}">Forças que seguram</text>'
    return _svg("0 0 660 232", c, "Campo de forças de Kurt Lewin")


def hipotese():
    partes = [("Achamos que,", "se fizermos X"), ("com tal grupo,", "quem quer testar"), ("o resultado", "será Y"), ("e mediremos", "assim")]
    c = ""
    for i, (t, s) in enumerate(partes):
        x = 10 + i * 162
        c += _caixa(x, 20, 146, 76, t, s, cheia=(i == 3))
        if i < 3:
            c += _seta(x + 148, 58, x + 160, 58)
    escala = [("Tarefa", "baixa incerteza"), ("Experimento", "incerteza moderada"), ("Truque", "incerteza extrema")]
    c += f'<line x1="40" y1="150" x2="620" y2="150" stroke="{CINZA}" stroke-width="2"/>'
    for i, (t, s) in enumerate(escala):
        x = 110 + i * 220
        r = 10 + i * 5
        c += f'<circle cx="{x}" cy="150" r="{r}" fill="var(--tom)" opacity="{0.45 + i * 0.25}"/>'
        c += f'<text x="{x}" y="190" text-anchor="middle" {F} font-size="15" font-weight="700" fill="{TINTA}">{t}</text>'
        c += f'<text x="{x}" y="208" text-anchor="middle" {F} font-size="12" fill="{CINZA}">{s}</text>'
    return _svg("0 0 660 220", c, "A hipótese de mudança em quatro partes e a escala de incerteza")


def tres_lentes():
    c = ""
    # Rogers: curva normal com segmentos
    import math
    pts = []
    for k in range(61):
        z = -3 + k * 0.1
        pts.append((15 + (z + 3) * 30, 120 - 80 * math.exp(-z * z / 2)))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    c += f'<path d="{d} L195,120 L15,120 Z" fill="var(--tom)" opacity=".18"/><path d="{d}" fill="none" stroke="var(--tom)" stroke-width="2.5"/>'
    for z in (-2, -1, 0, 1):
        x = 15 + (z + 3) * 30
        c += f'<line x1="{x}" y1="{120 - 80 * math.exp(-z * z / 2):.1f}" x2="{x}" y2="120" stroke="var(--tom)" stroke-width="1.5"/>'
    c += f'<text x="105" y="150" text-anchor="middle" {F} font-size="15" font-weight="700" fill="{TINTA}">Times</text><text x="105" y="168" text-anchor="middle" {F} font-size="12" fill="{CINZA}">Rogers · difusão</text>'
    # Satir
    c += '<path d="M240 70 L290 70 C305 70 305 115 320 112 C335 108 340 60 350 85 C360 110 370 40 385 45 L430 45" fill="none" stroke="var(--tom)" stroke-width="2.5"/>'
    c += f'<circle cx="290" cy="70" r="5" fill="var(--tom)"/><text x="290" y="58" text-anchor="middle" {F} font-size="11" fill="{CINZA}">elemento estranho</text>'
    c += f'<text x="335" y="138" text-anchor="middle" {F} font-size="11" fill="{CINZA}">caos</text><text x="420" y="35" text-anchor="end" {F} font-size="11" fill="{CINZA}">novo patamar</text>'
    c += f'<text x="335" y="160" text-anchor="middle" {F} font-size="15" font-weight="700" fill="{TINTA}">Indivíduos</text><text x="335" y="178" text-anchor="middle" {F} font-size="12" fill="{CINZA}">Satir · curva da mudança</text>'
    # ADKAR: degraus
    letras = "ADKAR"
    for i, l in enumerate(letras):
        x, h = 470 + i * 36, 22 + i * 18
        c += f'<rect x="{x}" y="{120 - h}" width="32" height="{h}" rx="5" fill="var(--tom)" opacity="{0.45 + i * 0.13:.2f}"/><text x="{x + 16}" y="{112}" text-anchor="middle" {F} font-size="14" font-weight="700" fill="#fff">{l}</text>'
    c += f'<text x="558" y="150" text-anchor="middle" {F} font-size="15" font-weight="700" fill="{TINTA}">Indivíduos</text><text x="558" y="168" text-anchor="middle" {F} font-size="12" fill="{CINZA}">ADKAR · cinco etapas</text>'
    return _svg("0 0 660 185", c, "Lentes dos times e das pessoas: Rogers para os times, Satir e ADKAR para os indivíduos")


def rede():
    import math
    c = ""
    cx, cy = 330, 128
    areas = 6
    for i in range(areas):
        a = -math.pi / 2 + i * 2 * math.pi / areas
        x, y = cx + 220 * math.cos(a), cy + 78 * math.sin(a)
        c += f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="var(--tom)" stroke-width="2" stroke-dasharray="5 5"/>'
        for j in (-1, 1):
            xx, yy = x + j * 34, y + 24 * (1 if y > cy + 1 else -1)
            c += f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{xx:.0f}" y2="{yy:.0f}" stroke="{CINZA}" stroke-width="1.5"/><circle cx="{xx:.0f}" cy="{yy:.0f}" r="7" fill="#FFFFFF" stroke="{CINZA}" stroke-width="1.5"/>'
        c += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="var(--tom)"/>'
    c += f'<circle cx="{cx}" cy="{cy}" r="40" fill="{TINTA}"/><text x="{cx}" y="{cy - 6}" text-anchor="middle" {F} font-size="13" font-weight="700" fill="#fff">Equipe de</text><text x="{cx}" y="{cy + 12}" text-anchor="middle" {F} font-size="13" font-weight="700" fill="#fff">mudança</text>'
    c += f'<circle cx="40" cy="262" r="9" fill="var(--tom)"/><text x="56" y="267" {F} font-size="13" fill="{TINTA}">agente de mudança</text>'
    c += f'<circle cx="230" cy="262" r="7" fill="#fff" stroke="{CINZA}" stroke-width="1.5"/><text x="244" y="267" {F} font-size="13" fill="{TINTA}">colegas da área</text>'
    return _svg("0 0 660 280", c, "Rede de agentes de mudança ligando a equipe às áreas")


def seis_dimensoes():
    import math
    nomes = ["Adoção", "Engajamento das áreas", "Equipe do produto", "Capacitação", "Uniformidade", "Autonomia"]
    cx, cy, r = 200, 125, 80
    c = ""
    hexa = " ".join(f"{cx + r * math.cos(math.pi / 6 + i * math.pi / 3):.0f},{cy + r * math.sin(math.pi / 6 + i * math.pi / 3):.0f}" for i in range(6))
    c += f'<polygon points="{hexa}" fill="var(--tom)" opacity=".15" stroke="var(--tom)" stroke-width="2"/>'
    for i, n in enumerate(nomes):
        a = -math.pi / 2 + i * math.pi / 3
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        c += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="var(--tom)"/>'
        tx, ty = cx + (r + 22) * math.cos(a), cy + (r + 22) * math.sin(a)
        anc = "middle" if abs(math.cos(a)) < .3 else ("start" if math.cos(a) > 0 else "end")
        c += f'<text x="{tx:.0f}" y="{ty + 5:.0f}" text-anchor="{anc}" {F} font-size="12" font-weight="700" fill="{TINTA}">{n}</text>'
    c += f'<text x="{cx}" y="{cy + 5}" text-anchor="middle" {F} font-size="14" font-weight="700" fill="var(--tom)">sucesso</text>'
    seq = [("Objetivo", "o que se quer"), ("Sinal", "o comportamento"), ("Métrica", "o número")]
    for i, (t, s) in enumerate(seq):
        y = 30 + i * 70
        c += _caixa(458, y, 192, 56, t, s, cheia=(i == 2))
        if i < 2:
            c += f'<line x1="554" y1="{y + 58}" x2="554" y2="{y + 66}" stroke="var(--tom)" stroke-width="2.5"/><polygon points="554,{y + 70} 548,{y + 61} 560,{y + 61}" fill="var(--tom)"/>'
    return _svg("0 0 660 250", c, "Seis dimensões do sucesso e a sequência objetivo, sinal e métrica")


def cartao_experimento():
    partes = [("Opção", "se implementarmos"), ("Problema", "iremos resolver"), ("Comportamento", "que queremos"), ("Medidas", "saberemos")]
    c = ""
    for i, (t, s) in enumerate(partes):
        x = 10 + i * 162
        c += _caixa(x, 16, 146, 76, t, s, cheia=(i == 3), ft=15, fs=12)
        if i < 3:
            c += _seta(x + 148, 54, x + 160, 54)
    marcos = [("Linha de base", "semana zero"), ("Medida de aprendizado", "avisa cedo"), ("Medida de resultado", "alvo e prazo")]
    c += f'<line x1="60" y1="140" x2="600" y2="140" stroke="var(--tom)" stroke-width="3"/><polygon points="610,140 598,133 598,147" fill="var(--tom)"/>'
    for i, (t, s) in enumerate(marcos):
        x = 90 + i * 240
        c += f'<circle cx="{x}" cy="140" r="11" fill="{"#FFFFFF" if i == 0 else "var(--tom)"}" stroke="var(--tom)" stroke-width="3"/>'
        c += f'<text x="{x}" y="178" text-anchor="middle" {F} font-size="15" font-weight="700" fill="{TINTA}">{t}</text>'
        c += f'<text x="{x}" y="196" text-anchor="middle" {F} font-size="12" fill="{CINZA}">{s}</text>'
    c += f'<text x="630" y="122" text-anchor="end" {F} font-size="12" fill="{CINZA}">de duas a seis semanas</text>'
    return _svg("0 0 660 205", c, "Cartão de experimento em quatro partes e a linha do tempo das medidas")


def campeoes():
    import math
    c = ""
    X0, SD, BASE, ALT = 40, 96, 170, 130
    def px(z): return X0 + (z + 3) * SD
    def py(z): return BASE - ALT * math.exp(-z * z / 2)
    d = "M" + " L".join(f"{px(-3 + k * .05):.1f},{py(-3 + k * .05):.1f}" for k in range(121))
    c += f'<path d="{d} L{px(3):.0f},{BASE} L{px(-3):.0f},{BASE} Z" fill="var(--tom)" opacity=".14"/><path d="{d}" fill="none" stroke="var(--tom)" stroke-width="2.5"/>'
    cortes = [-2, -1, 0, 1]
    for z in cortes:
        c += f'<line x1="{px(z):.0f}" y1="{py(z):.0f}" x2="{px(z):.0f}" y2="{BASE}" stroke="var(--tom)" stroke-width="1.5"/>'
    nomes = [(-2.5, "Inovadores"), (-1.5, "Adotantes iniciais"), (-.5, "Maioria inicial"), (.5, "Maioria tardia"), (2, "Retardatários")]
    for k, (z, n) in enumerate(nomes):
        c += f'<text x="{px(z):.0f}" y="{BASE + (20 if k % 2 == 0 else 38)}" text-anchor="middle" {F} font-size="12" fill="{TINTA}">{n}</text>'
    for z in (-1.75, -1.35):
        x, y = px(z), py(z) - 14
        pts = " ".join(f"{x + (9 if k % 2 == 0 else 4) * math.cos(-math.pi / 2 + k * math.pi / 5):.1f},{y + (9 if k % 2 == 0 else 4) * math.sin(-math.pi / 2 + k * math.pi / 5):.1f}" for k in range(10))
        c += f'<polygon points="{pts}" fill="{TINTA}"/>'
    c += f'<text x="{px(-1.55):.0f}" y="{py(-1.55) - 44:.0f}" text-anchor="middle" {F} font-size="13" font-weight="700" fill="{TINTA}">campeões</text>'
    return _svg("0 0 660 218", c, "Curva de adoção de Rogers com os campeões entre os adotantes iniciais")


FIG = {
    "O motor Lean Change": motor,
    "Contact, Bearing e Navigate": contact_bearing_navigate,
    "Perspectivas e campo de forças": campo_de_forcas,
    "A tríade do motor, passo a passo": motor,
    "Métricas de experimentação": cartao_experimento,
    "A rede de campeões": campeoes,
    "As lentes de cada nível": tres_lentes,
    "Rede de agentes e princípios guia": rede,
    "Seis dimensões e o método objetivo, sinal e métrica": seis_dimensoes,
}

CRED = {"01": "Sebastien Bonneval / Unsplash", "02": "Sebastien Bonneval / Unsplash", "03": "Sebastien Bonneval / Unsplash",
        "04": "Sebastien Bonneval / Unsplash", "08": "Annie Vo / Unsplash"}

CSS = (".bloco__foto{margin:14px 0 18px;border-radius:14px;overflow:hidden;position:relative}"
       ".bloco__foto img{display:block;width:100%;height:auto;aspect-ratio:1200/380;object-fit:cover}"
       ".bloco__foto figcaption{position:absolute;right:10px;bottom:8px;font-size:11px;color:#FBEEE5;opacity:.85}"
       ".figura{margin:14px 0 18px;padding:16px;background:#FFFFFF;border:1px solid var(--linha);border-radius:14px}"
       ".figura{overflow-x:auto}.figura svg{display:block;width:100%;min-width:560px;height:auto}"
       "@media print{.bloco__foto{display:none}}")
