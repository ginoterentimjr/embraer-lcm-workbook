# -*- coding: utf-8 -*-
"""Workbook digital · Lean Change Management · Embraer (14 e 15/12/2026).
   python3 build.py            -> site do participante em docs/
   python3 build.py professor  -> arquivo único da versão do professor em professor/
"""
import sys, os, base64, html, json, shutil

RAIZ = os.path.dirname(os.path.abspath(__file__))
_c = json.load(open(os.path.join(RAIZ, "conteudo.json"), encoding="utf-8"))
ENCONTROS, CAMINHO = _c["encontros"], _c["caminho"]
PROF = len(sys.argv) > 1 and sys.argv[1] == "professor"
TITULO = "Lean Change Management · Embraer"
import figuras as FG
CSS = open(os.path.join(RAIZ, "src", "estilo.css"), encoding="utf-8").read() + FG.CSS
JS = "\n".join(open(os.path.join(RAIZ, "src", f), encoding="utf-8").read() for f in ("app.js", "conta.js", "duvidas.js"))
PAINEL_JS = open(os.path.join(RAIZ, "src", "painel.js"), encoding="utf-8").read()
API = open(os.path.join(RAIZ, "api.txt"), encoding="utf-8").read().strip() if os.path.exists(os.path.join(RAIZ, "api.txt")) else ""
ICON_DIR = os.path.join(RAIZ, "src", "icons")
ABRE = {1: "2026-12-14", 2: "2026-12-15"}
DATA_TXT = {1: "14/12", 2: "15/12"}
e = html.escape


def img_url(nome):
    if PROF:
        return "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(RAIZ, "src", "img", nome), "rb").read()).decode()
    return f"img/{nome}"


def icone(nome, cor="#FFFFFF", tam=28, sw=1.8):
    import re as _re
    t = open(os.path.join(ICON_DIR, nome + ".svg"), encoding="utf-8").read()
    t = _re.sub(r"<!--.*?-->", "", t, flags=_re.S)
    t = t.replace('width="24"', f'width="{tam}"', 1).replace('height="24"', f'height="{tam}"', 1)
    return t.replace('stroke="currentColor"', f'stroke="{cor}"').replace('stroke-width="2"', f'stroke-width="{sw}"').replace("\n", "")

IC_BLOCO = {"O que é gestão de mudanças": "route", "Duas abordagens": "split", "Por onde começar": "compass", "Alinhamento": "map-pin",
            "Experimentos": "flask-conical", "Respostas e capacitação": "users", "O framework da equipe": "network", "A Tela da Mudança": "layout-grid",
            "Critérios e encaminhamentos": "gauge", "Critérios de sucesso": "gauge", "Lentes e campeões": "users", "O motor completo": "flask-conical"}
IC_ENC = {1: "sunrise", 2: "flag"}

def campo(c):
    """c = dict(k, rotulo, tipo, dica, ...) -> html do campo."""
    k, tipo = c.get("k", ""), c.get("tipo", "area")
    rot = f'<label for="{k}"><b>{e(c["rotulo"])}</b></label>' if c.get("rotulo") else ""
    dica = f'<p class="dica">{e(c["dica"])}</p>' if c.get("dica") else ""
    if tipo == "area":
        corpo = f'<textarea id="{k}" data-k="{k}" rows="{c.get("linhas", 3)}" placeholder="{e(c.get("ph", ""))}"></textarea>'
    elif tipo == "texto":
        corpo = f'<input type="text" id="{k}" data-k="{k}" placeholder="{e(c.get("ph", ""))}">'
    elif tipo == "escolha":
        ops = "".join(f"<option>{e(o)}</option>" for o in [""] + c["opcoes"])
        corpo = f'<select id="{k}" data-k="{k}">{ops}</select>'
    elif tipo == "espelho":
        vz = c.get("vazio", "Ainda sem registro no Encontro 1.")
        return f'<div class="campo espelho">{rot}{dica}<div class="espelho__v" data-espelho="{c["de"]}" data-vazio="{e(vz)}">{e(vz)}</div></div>'
    elif tipo == "notas":  # cinco dimensões, nota de 1 a 5
        cels = "".join(
            f'<div class="nota"><label for="{k}.{d}"><b>{e(n)}</b></label><select id="{k}.{d}" data-k="{k}.{d}">'
            + "".join(f"<option>{o}</option>" for o in ["", "1", "2", "3", "4", "5"]) + "</select></div>"
            for d, n in c["dims"])
        corpo = f'<div class="notas">{cels}</div>'
    elif tipo == "lacunas":  # frases com lacuna e banco de números
        linhas = "".join(
            f'<li><input class="lacuna" type="text" inputmode="numeric" data-k="{k}.{i}" data-gab="{e(g)}" aria-label="lacuna {i + 1}"> <span>{e(fr)}</span></li>'
            for i, (g, fr) in enumerate(c["frases"]))
        corpo = (f'<p class="banco"><b>Banco de Números:</b> {e(c["banco"])}. Cada número entra uma vez, e três sobram.</p>'
                 f'<ol class="lacunas">{linhas}</ol>'
                 f'<button type="button" class="btn btn--sec" data-conferir>Conferir as respostas</button>')
    elif tipo == "associar":
        linhas = "".join(
            f'<li><span>{e(s)}</span><select data-k="{k}.{i}" data-gab="{e(g)}">'
            + "".join(f"<option>{e(o)}</option>" for o in [""] + c["opcoes"]) + "</select></li>"
            for i, (s, g) in enumerate(c["pares"]))
        corpo = f'<ol class="associar">{linhas}</ol><button type="button" class="btn btn--sec" data-conferir>Conferir as respostas</button>'
    elif tipo == "detalhes":  # campos agrupados, recolhíveis
        return (f'<details class="campo campo--det"><summary>{e(c["rotulo"])}</summary>' + "".join(campo(x) for x in c["campos"])
                + "</details>")
    elif tipo == "imagem":  # a história em imagem: o serviço chama o Claude e o modelo de imagem
        if PROF:
            return (f'<div class="campo">{rot}<p class="dica">Na página do participante, o botão “{e(c["botao"])}” envia o texto '
                    f'ao serviço, que devolve a imagem da cena (até três versões).</p></div>')
        return (f'<div class="campo imagem" data-imagem="{e(c["img"])}" data-de="{e(" ".join(c["de"]))}" data-rotulos="{e("|".join(c["rot"]))}">'
                f'{rot}<p class="dica">{e(c["aviso"])}</p>'
                f'<label class="imagem__aj"><span>Ajuste, se quiser (opcional)</span><input type="text" data-img-ajuste maxlength="300" placeholder="Por exemplo: à noite, na sala de controle, com mais pessoas"></label>'
                f'<p class="imagem__acoes"><button type="button" class="btn" data-img-pedir>{icone("image", "#FFFFFF", 20, 2)} {e(c["botao"])}</button>'
                f'<span class="imagem__rest" data-img-rest></span></p><p class="imagem__msg" data-img-msg aria-live="polite"></p>'
                f'<figure class="imagem__fig" data-img-fig hidden><img alt="A imagem gerada a partir do texto"><figcaption data-img-cena></figcaption>'
                f'<a class="btn btn--sec" data-img-baixar download="historia-do-futuro.jpg" href="#">Baixar a imagem</a></figure></div>')
    elif tipo == "tabela":
        cab = "".join(f"<th>{e(h['t'])}</th>" for h in c["colunas"])
        lin = ""
        for r in range(c["n"]):
            tds = ""
            for j, h in enumerate(c["colunas"]):
                kk = f"{k}.{r}.{j}"
                if h.get("opcoes"):
                    inp = f'<select data-k="{kk}" aria-label="{e(h["t"])}">' + "".join(f"<option>{e(o)}</option>" for o in [""] + h["opcoes"]) + "</select>"
                else:
                    inp = f'<textarea data-k="{kk}" rows="2" aria-label="{e(h["t"])}" placeholder="{e(h.get("ph", ""))}"></textarea>'
                tds += f'<td data-th="{e(h["t"])}">{inp}</td>'
            lin += f"<tr>{tds}</tr>"
        extra = ('<div class="mapa" data-mapa="' + k + '"></div>' if c.get("mapa") else "") + ('<div class="curva" data-curva="' + k + '"></div>' if c.get("curva") else "")
        corpo = f'<div class="tabela-w"><table class="tabela" data-tabela="{k}"><thead><tr>{cab}</tr></thead><tbody>{lin}</tbody></table></div>{extra}'
    return f'<div class="campo">{rot}{dica}{corpo}</div>'



def bloco_html(b, enc):
    o = f'<section class="bloco" id="{b["id"]}" style="--tom:{b["tom"]}">'
    o += f'<div class="eyebrow"><span>{e(b["num"])} · {e(b["nome"].upper())}</span><i></i></div>'
    o += f'<div class="bloco__t"><span class="disco">{icone(IC_BLOCO[b["nome"]])}</span><h2>{b["titulo"]}</h2></div>'
    _cr = FG.CRED.get(b['num'])
    o += (f'<figure class="bloco__foto"><img src="{img_url("b" + b["num"] + ".jpg")}" alt="">' + (f'<figcaption>Foto: {e(_cr)}</figcaption>' if _cr else '') + '</figure>') if os.path.exists(os.path.join(RAIZ, 'src', 'img', 'b' + b['num'] + '.jpg')) else ''
    o += f'<p class="pergunta">{e(b["pergunta"])}</p>'
    o += '<div class="capaz"><b>Ao término deste bloco, você será capaz de:</b><ol>' + "".join(f"<li>{e(x)}</li>" for x in b["capaz"]) + "</ol></div>"
    for it in b["itens"]:
        t = it["t"]
        if t == "conceito":
            o += f'<article class="conceito"><span class="tag">CONCEITO</span><h3>{e(it["titulo"])}</h3>' + (FG.FIG[it['titulo']]() if it['titulo'] in FG.FIG else '') + it['html']
            if it.get("fonte"):
                o += f'<p class="fonte">Fonte: {e(it["fonte"])}</p>'
            o += "</article>"
        elif t == "case":
            o += (f'<article class="case"><div class="case__cab"><span class="disco disco--p">{icone("trending-up", tam=22)}</span>'
                  f'<span class="case__k">CASE · {e(it["setor"].upper())}</span><span class="case__emp">{e(it["empresa"])}</span></div>'
                  f'<h3>{e(it["titulo"])}</h3>{it["html"]}<p class="case__licao"><b>Para a mudança de vocês</b>{e(it["licao"])}</p>'
                  f'<p class="fonte">Fonte: {e(it["fonte"])}</p></article>')
        elif t == "reflexao":
            o += (f'<article class="reflexao"><div class="reflexao__cab"><span class="disco disco--p">{icone("pen-line", tam=22)}</span>'
                  f'<span class="reflexao__k">{e(it["titulo"].upper())}</span></div>'
                  '<div class="registro"><span class="registro__t">O SEU REGISTRO</span>' + "".join(campo(c) for c in it["campos"]) + "</div>"
                  + ("" if PROF else caixa_duvida(f'{b["nome"]} · reflexão', "Perguntar ao Gino Terentim sobre este ponto")) + "</article>")
    return o + "</section>"


def caminho_html(atual, grande=False):
    o = f'<div class="rota rota--2{" rota--grande" if grande else ""}">'
    o += ('<svg class="rota__linha" viewBox="0 0 1000 200" preserveAspectRatio="none" aria-hidden="true">'
          '<path d="M250,62 C420,62 580,138 750,138"/></svg>')
    for n, nome, data, tom, prod, grupo in CAMINHO:
        cls = "aqui" if n == atual else ""
        tag = "span" if PROF else "a"
        href = "" if PROF else f' href="e{n}.html"'
        trava = "" if PROF or n == atual else f' data-abre="{ABRE[n]}" data-abre-txt="Abre em {DATA_TXT[n]}"'
        rod = "Você está aqui" if n == atual else "Abrir o dia"
        o += (f'<{tag} class="parada {cls}" data-parada="{n}" style="--tom:{tom}"{href}{trava}>'
              f'<span class="parada__foto" style="background-image:url({img_url(f"p{n}.jpg")})"><span class="parada__n">{n}</span><span class="parada__ic">{icone(IC_ENC[n], tam=22)}</span></span>'
              f'<span class="parada__k">{e(grupo.upper())} · {e(data.split(" · ")[0])}</span>'
              f'<b>{e(nome)}</b><em>{e(prod)}</em><small class="parada__c">{rod}</small></{tag}>')
    return o + "</div>"


def pagina(titulo, corpo, pg, fontes_css, extra_js="", n_enc=None):
    nav = "" if PROF else ('<nav class="nav"><a href="index.html">Meu mapa</a><a href="e1.html">Dia 1</a><a href="e2.html">Dia 2</a>'
                           '<a href="mentoria.html">Mentoria</a></nav><span class="conta" data-conta></span>')
    if n_enc is None:
        n_enc = int(pg[1:]) if pg.startswith("e") and pg[1:].isdigit() else 0
    cfg = "" if PROF else f'<script>window.CM4AI={{api:{json.dumps(API)},encontro:{n_enc}}};</script>'
    selo = '<span class="selo-prof">VERSÃO DO PROFESSOR</span>' if PROF else ""
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title><meta name="robots" content="noindex">
<style>{fontes_css}{CSS}{CSS_X}</style></head>
<body data-pg="{pg}">
<header class="topo"><a class="marca" href="{'#' if PROF else 'index.html'}"><img src="{MARCA}" alt=""><span><b>GINO TERENTIM</b><i>RETHINKING LEARNING</i></span></a>{selo}{nav}</header>
<main>{corpo}</main>
<footer class="rodape"><span>Lean Change Management com LEGO Serious Play · Embraer · 14 e 15 de dezembro de 2026</span><span>Rethinking Learning</span></footer>
{cfg}<script>{JS}{extra_js}</script></body></html>"""


CSS_X = """
.rota--3{grid-template-columns:repeat(3,1fr)}.rota--3 .rota__fases{grid-template-columns:repeat(3,1fr)}
.rota--4{grid-template-columns:repeat(4,1fr)}.rota--4 .rota__fases{grid-template-columns:repeat(4,1fr)}
@media (max-width:760px){.rota--3,.rota--4{grid-template-columns:1fr}}
.trava{display:none}html.fechado main>*{display:none!important}html.fechado main>.trava{display:block!important}
.trava__acao{display:flex;flex-wrap:wrap;align-items:center;gap:14px;margin:6px 0 18px}
.cartao--destaque{box-shadow:0 0 0 4px #fff,0 0 0 7px var(--tom);margin:6px 0 26px}
.cartao--destaque[hidden]{display:none!important}.cartao--destaque>span:nth-child(2){display:flex;flex-direction:column;gap:4px}
.trava__acao .btn{width:auto}
.cartao--destaque .cartao__btn{margin-left:auto;flex:none;background:#fff;color:var(--tom);border-radius:10px;padding:12px 18px;font-weight:700;font-size:16px}
@media (max-width:760px){.cartao--destaque{flex-wrap:wrap}.cartao--destaque .cartao__btn{margin-left:0}}
.caminho-aviso{display:inline-block;margin:6px 0 10px;padding:6px 14px;border-radius:14px;background:#FBEEE5;color:#B04A1C;
  font-weight:700;font-size:14px;letter-spacing:.4px}
.caminho-aviso--neutro{background:#F1ECE4;color:#5A5045}
ol.pergs{margin:4px 0 12px;padding-left:22px}ol.pergs li{font-weight:700;margin:4px 0;line-height:1.4}
.campo--det{border:1.5px solid #E2D9CD;border-radius:12px;padding:8px 14px;margin:10px 0;background:#FBF8F3}
.campo--det summary{cursor:pointer;font-weight:700;color:#B04A1C;padding:4px 0}
.imagem{border:2px dashed #E7B59C;border-radius:14px;padding:12px 16px;background:#FDF6F1}
.imagem__aj{display:block;margin:8px 0}.imagem__aj span{display:block;font-size:14px;color:#6E6259;margin-bottom:4px}
.imagem__acoes{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin:8px 0 4px}
.imagem__acoes .btn svg{vertical-align:-4px}.imagem__rest{font-size:14px;color:#6E6259}
.imagem__msg{font-size:15px;color:#B04A1C;font-weight:700;min-height:1px;margin:4px 0}
.imagem--gerando .imagem__msg::after{content:"";display:inline-block;width:14px;height:14px;margin-left:8px;border:2px solid #B04A1C;
  border-right-color:transparent;border-radius:50%;animation:gira .8s linear infinite;vertical-align:-2px}
@keyframes gira{to{transform:rotate(360deg)}}
.imagem__fig{margin:10px 0 4px}.imagem__fig img{width:100%;border-radius:12px;display:block;box-shadow:none}
.imagem__fig figcaption{font-size:14px;color:#6E6259;margin:6px 0 8px;font-style:italic}
.voz{margin:8px 0 4px}
.voz__acoes{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin:6px 0 4px}
.voz__acoes .btn svg{vertical-align:-4px}.voz__acoes .btn[disabled]{opacity:.5;cursor:default}
.voz__tempo{font-size:15px;font-weight:700;color:#B04A1C;font-variant-numeric:tabular-nums}
.voz--gravando .voz__tempo::before{content:"";display:inline-block;width:10px;height:10px;border-radius:50%;background:#C62828;
  margin-right:8px;animation:pisca 1s ease-in-out infinite}
@keyframes pisca{50%{opacity:.25}}
.voz--gravando [data-voz-gravar]{background:#2A211C}
.voz__roteiro{border:1.5px solid #E2D9CD;border-radius:12px;padding:8px 14px;margin:8px 0;background:#FBF8F3;font-size:15px}
.voz__roteiro p{margin:2px 0 6px;color:#5A5045}.voz__roteiro ol{margin:0;padding-left:20px}.voz__roteiro li{margin:3px 0;color:#5A5045}
.voz__roteiro li b{color:#2A211C}
.voz__msg{font-size:15px;color:#B04A1C;font-weight:700;min-height:1px;margin:4px 0}
.voz--ocupado .voz__msg::after{content:"";display:inline-block;width:14px;height:14px;margin-left:8px;border:2px solid #B04A1C;
  border-right-color:transparent;border-radius:50%;animation:gira .8s linear infinite;vertical-align:-2px}
textarea.sugerido{border-color:#E7B59C;background:#FDF6F1}
/* ---------- Mentor de experimentos: conversa no estilo de aplicativo de mensagens ---------- */
.mentorx{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:24px;margin-top:28px;align-items:start}
.zap{display:flex;flex-direction:column;height:min(78vh,760px);min-height:520px;border-radius:22px;overflow:hidden;border:1px solid var(--linha);box-shadow:0 10px 30px rgba(42,33,28,.12);background:#EFE6DA}
.zap__topo{display:flex;align-items:center;gap:12px;padding:12px 16px;background:var(--tinta);color:#FBEEE5}
.zap__av{flex:none;width:44px;height:44px;border-radius:50%;background:var(--lar);display:flex;align-items:center;justify-content:center}
.zap__topo b{display:block;font-size:16px;line-height:1.2}
.zap__topo i{font-style:normal;font-size:12.5px;color:#D9CBBE}
.zap__fundo{flex:1;overflow-y:auto;padding:18px 14px 10px;display:flex;flex-direction:column;gap:8px;
  background-color:#EFE6DA;background-image:radial-gradient(rgba(201,162,77,.22) 1.2px,transparent 1.3px),radial-gradient(rgba(176,74,28,.08) 1.2px,transparent 1.3px);background-size:26px 26px,26px 26px;background-position:0 0,13px 13px}
.zap__msg{max-width:84%;padding:9px 12px 6px;border-radius:14px;font-size:15.5px;line-height:1.5;color:var(--tinta);box-shadow:0 1px 1.5px rgba(42,33,28,.12);position:relative;word-wrap:break-word}
.zap__msg p{margin:0 0 .45em}
.zap__msg p:last-child{margin:0}
.zap__msg ul,.zap__msg ol{margin:.2em 0 .45em;padding-left:1.2em}
.zap__msg li{margin:.1em 0}
.zap__msg--mentor{align-self:flex-start;background:#FFFFFF;border-top-left-radius:4px}
.zap__msg--pessoa{align-self:flex-end;background:#FCDCC8;border-top-right-radius:4px}
.zap__meta{display:flex;justify-content:flex-end;align-items:center;gap:8px;font-size:11.5px;color:var(--fraco);margin-top:2px}
.zap__visto{color:#2F6B6F;font-weight:700;letter-spacing:-2px}
.zap__copiar{font:inherit;font-size:11.5px;font-weight:600;color:var(--lar);background:none;border:0;padding:0;cursor:pointer}
.zap__aviso{align-self:center;max-width:90%;text-align:center;font-size:13.5px;background:#FFF6E6;color:var(--corpo);border-radius:10px;padding:7px 12px;box-shadow:0 1px 1px rgba(42,33,28,.08)}
.zap__aviso .btn{display:inline-block;margin-top:8px}
.zap__digitando{display:flex;gap:5px;padding:12px 14px}
.zap__digitando span{width:8px;height:8px;border-radius:50%;background:var(--fraco);opacity:.4;animation:zapd 1.2s infinite}
.zap__digitando span:nth-child(2){animation-delay:.2s}
.zap__digitando span:nth-child(3){animation-delay:.4s}
.zap__chips{display:flex;flex-wrap:wrap;gap:8px;padding:8px 12px;background:#E7DCCD}
.zap__chips button{flex:none;font:inherit;font-size:13.5px;font-weight:600;color:var(--tinta);background:#FFFFFF;border:1px solid var(--linha);border-radius:999px;padding:6px 12px;cursor:pointer}
.zap__chips button:hover{border-color:var(--lar);color:var(--lar)}
.zap__chips button:disabled{opacity:.5;cursor:default}
.zap__barra{display:flex;align-items:flex-end;gap:10px;padding:10px 12px;background:#E7DCCD}
.zap__barra textarea{flex:1;resize:none;font:inherit;font-size:15.5px;line-height:1.45;border:0;border-radius:22px;padding:10px 16px;background:#fff;color:var(--tinta);max-height:140px;outline-offset:2px}
.zap__barra button{flex:none;width:46px;height:46px;border-radius:50%;border:0;background:var(--lar);display:flex;align-items:center;justify-content:center;cursor:pointer}
.zap__barra button:disabled{opacity:.55;cursor:default}
.zap__barra [hidden]{display:none!important}
.zap__mic{touch-action:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none;transition:transform .15s,background .15s}
.zap__barra--gravando .zap__mic{background:#C8372A;transform:scale(1.14);box-shadow:0 0 0 7px rgba(200,55,42,.18)}
.zap__grava{flex:1;min-width:0;display:flex;align-items:center;gap:12px;min-height:46px;background:#fff;border-radius:23px;padding:0 4px 0 6px}
.zap__barra .zap__grava-x{width:38px;height:38px;background:transparent}
.zap__barra .zap__grava-ok{width:38px;height:38px;margin-left:auto}
.zap__ponto{flex:none;width:10px;height:10px;border-radius:50%;background:#C8372A;animation:zapp 1s infinite}
.zap__grava-t{flex:none;font-weight:700;font-variant-numeric:tabular-nums;color:var(--tinta)}
.zap__grava-dica{flex:1;min-width:0;font-size:13.5px;color:var(--fraco);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.zap__msg--audio{min-width:min(270px,84%)}
.zap__audio{display:flex;align-items:center;gap:10px;margin:2px 0 6px}
.zap__audio-ic{flex:none;width:34px;height:34px;border-radius:50%;background:var(--lar);display:flex;align-items:center;justify-content:center}
.zap__onda{flex:1;display:flex;align-items:center;gap:2px;height:24px}
.zap__onda i{flex:1;max-width:4px;height:35%;border-radius:2px;background:#B04A1C;opacity:.5}
.zap__onda i:nth-child(2n){height:60%}
.zap__onda i:nth-child(3n){height:85%}
.zap__onda i:nth-child(5n){height:45%}
.zap__onda i:nth-child(7n){height:100%}
.zap__audio-dur{flex:none;font-size:12.5px;color:var(--corpo);font-variant-numeric:tabular-nums}
.zap__transc{margin:0;padding-top:6px;border-top:1px solid rgba(176,74,28,.2);font-size:14.5px;color:var(--corpo)}
.mentorx__lado{display:flex;flex-direction:column;gap:14px}
.mentorx__card{background:var(--papel);border:1px solid var(--linha);border-radius:16px;padding:18px 20px}
.mentorx__card h3{font-size:18px;margin:0 0 .5em}
.mentorx__card p{margin:0;font-size:15px}
.mentorx__passos{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}
.mentorx__passos li{display:flex;gap:12px;align-items:flex-start;font-size:15px}
.mentorx__passos .disco{flex:none;width:38px;height:38px}
.mentorx__passos b{display:block;color:var(--tinta)}
.mentorx{grid-template-columns:1fr}
.zap{height:76vh}
.zap__chips{flex-wrap:nowrap;overflow-x:auto}
.zap__limpar{margin-left:auto;flex:none;background:transparent;border:1px solid rgba(251,238,229,.45);color:#FBEEE5;border-radius:999px;padding:6px 12px;font:inherit;font-size:12.5px;line-height:1.2;cursor:pointer}
.zap__limpar:hover{background:rgba(251,238,229,.12)}
/* Mentor da rede de campeões: conversa e painel da rede lado a lado */
.mentorx--rede{grid-template-columns:minmax(0,1fr) minmax(0,1.15fr)}
.mentorx--rede{grid-template-columns:1fr}
@media (max-width:860px){.mentorx{grid-template-columns:1fr}.zap{height:76vh}.zap__chips{flex-wrap:nowrap;overflow-x:auto}}
@media (max-width:900px){.mentorx--rede{grid-template-columns:1fr}}
.zap [hidden]{display:none!important}
.zap__ctx{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;padding:8px 14px;background:#F6F2EC;border-bottom:1px solid var(--linha)}
.zap__ctx span{font-size:12.5px;font-weight:700;letter-spacing:1px;color:var(--fraco);text-transform:uppercase}
.zap__ctx div{display:flex;gap:6px;align-items:center}
.zap__ctx button{border:1.5px solid var(--linha);background:#fff;border-radius:16px;padding:4px 12px;font:inherit;font-size:14px;cursor:pointer;color:var(--tinta)}
.zap__ctx button[aria-pressed=true]{background:var(--tinta);border-color:var(--tinta);color:#FBEEE5;font-weight:700}
.pede-mentor{display:flex;gap:12px;align-items:center;margin:12px 0;padding:10px 14px;border-radius:14px;background:#F1ECE4;border-left:6px solid #B04A1C}
.pede-mentor b{color:var(--tinta)}.pede-mentor a{margin-left:auto;white-space:nowrap}
@media (max-width:760px){.pede-mentor{flex-wrap:wrap}.pede-mentor a{margin-left:0}}

.rota--2{grid-template-columns:repeat(2,1fr);max-width:760px;margin-left:auto;margin-right:auto}
@media (max-width:760px){.rota--2{grid-template-columns:1fr}}
.conceito .tag{display:inline-block;font-size:12px;font-weight:700;letter-spacing:2px;color:var(--tom);margin-bottom:2px}
.case{position:relative;margin:22px 0;padding:22px 24px 16px;border-radius:16px;background:#1F1916;color:#EDE3D8;border-left:8px solid var(--tom)}
.case h3{color:#FFFFFF;margin:8px 0 10px;font-size:22px}.case p{color:#E5D9CC;line-height:1.6}
.case__cab{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.case__k{font-size:12px;font-weight:700;letter-spacing:2px;color:#F0A47D}
.case__emp{margin-left:auto;font-weight:700;color:#C9A24D;font-size:15px}
.case__licao{margin:14px 0 6px;padding:12px 14px;border-radius:10px;background:#2E2520;color:#FBEEE5!important}
.case__licao b{display:block;font-size:12px;letter-spacing:2px;color:#E5662C;margin-bottom:4px;text-transform:uppercase}
.case .fonte{color:#A89B8E;font-size:13px}
.disco--p{width:40px;height:40px;min-width:40px;background:var(--tom)}
.reflexao{margin:22px 0 8px;padding:18px 22px;border-radius:16px;background:#FBF6F0;border:1.5px solid #E2D9CD;border-top:6px solid var(--tom)}
.reflexao__cab{display:flex;align-items:center;gap:12px;margin-bottom:6px}
.reflexao__k{font-size:13px;font-weight:700;letter-spacing:2px;color:var(--tom)}
"""

def caixa_duvida(atividade, rotulo="Perguntar ao facilitador sobre essa atividade"):
    return (f'<div class="duvidas" data-duvida="{e(atividade)}"><p class="mentor"><button type="button" class="btn btn--mentor" data-duvida-abrir>{rotulo}</button></p>'
            '<div class="duvidas__form" hidden><label class="duvidas__l">A sua dúvida para o Gino Terentim<textarea rows="4" placeholder="Escreva a dúvida com o contexto da atividade. Use o papel das pessoas, e não o nome."></textarea></label>'
            '<div class="duvidas__acoes"><button type="button" class="btn" data-duvida-enviar>Enviar a dúvida</button><button type="button" class="btn btn--sec" data-duvida-cancelar>Cancelar</button></div></div>'
            '<p class="duvidas__msg" aria-live="polite"></p><div class="duvidas__lista"></div></div>')


def barra():
    return ('<div class="aviso-conta" data-aviso-conta hidden><b>Entre com o seu e-mail para gravar as respostas na sua página do encontro.</b> Sem entrar, elas ficam só neste navegador. <a class="btn" href="index.html">Entrar</a></div>'
            '<div class="barra"><span class="barra__s" data-salvo>As respostas ficam gravadas na sua página do encontro.</span>'
            '<button type="button" class="btn btn--sec" data-exportar>Exportar as minhas respostas</button>'
            '<button type="button" class="btn btn--sec" data-imprimir>Imprimir ou salvar em PDF</button></div>')



def barra():
    return ('<div class="aviso-conta" data-aviso-conta hidden><b>Entre com o seu e-mail para gravar as respostas na sua página.</b> Sem entrar, elas ficam só neste navegador. <a class="btn" href="index.html">Entrar</a></div>'
            '<div class="barra"><span class="barra__s" data-salvo>As respostas ficam gravadas na sua página.</span>'
            '<button type="button" class="btn btn--sec" data-exportar>Exportar as minhas respostas</button>'
            '<button type="button" class="btn btn--sec" data-imprimir>Imprimir ou salvar em PDF</button></div>')


def materiais_html(n, enc):
    """Slides do dia em PDF: o arquivo só entra no site depois do encerramento do dia (src/materiais)."""
    nome = f"Embraer_LCM_Dia-{n}_Slides.pdf"
    src = os.path.join(RAIZ, "src", "materiais", nome)
    base = 'style="display:block;border-radius:12px;padding:14px 16px;margin:14px 0 4px;text-decoration:none'
    if os.path.exists(src):
        dst = os.path.join(RAIZ, "docs", "materiais"); os.makedirs(dst, exist_ok=True)
        shutil.copy(src, os.path.join(dst, nome))
        return (f'<a class="mat" href="materiais/{nome}" download {base};background:var(--tinta);color:#fff">'
                f'<b style="display:block;font-size:12px;letter-spacing:.12em;color:#E7C972">SLIDES DO DIA {n} · PDF</b>'
                f'<span style="font-size:17px;font-weight:700">Baixar os slides do Dia {n}</span></a>')
    return (f'<div class="mat" {base};border:2px dashed #C9BFB2;color:var(--tinta)">'
            f'<b style="display:block;font-size:12px;letter-spacing:.12em;color:#8D8377">SLIDES DO DIA {n} · PDF</b>'
            f'<span style="font-size:16px;font-weight:700">Disponíveis ao fim do Dia {n}</span>'
            f'<span style="display:block;font-size:14px">O arquivo entra aqui depois das 17h de {e(enc["data"])}.</span></div>')


def encontro_html(enc):
    n = enc["n"]
    fst = f';--foto:url({img_url(f"e{n}.jpg")})'
    o = f'<section class="capa capa--foto" style="--tom:{enc["tom"]}{fst}"><p class="capa__k">DIA {n} · {e(enc["data"].upper())} · SÃO JOSÉ DOS CAMPOS</p><h1>{enc["titulo"]}</h1>'
    o += f'<p class="capa__l">{e(enc["lede"])}</p></section>'
    o += '<section class="bloco bloco--abre"><div class="capaz"><b>Ao término deste dia, os participantes serão capazes de:</b><ol>' + "".join(f"<li>{e(x)}</li>" for x in enc["capaz"]) + "</ol></div>"
    if not PROF:
        o += materiais_html(n, enc)
    o += "<h3>Onde estamos no caminho</h3>" + caminho_html(n)
    o += '<h3>Neste dia</h3><ol class="indice">' + "".join(f'<li style="--tom:{b["tom"]}"><a href="#{b["id"]}"><b>{e(b["num"])}</b> {e(b["nome"])}</a><span>{e(b.get("constroi", ""))}</span></li>' for b in enc["blocos"]) + "</ol>"
    if not PROF:
        o += barra()
    o += "</section>"
    for b in enc["blocos"]:
        o += bloco_html(b, enc)
    if not PROF:
        o += '<section class="bloco">' + barra() + "</section>"
    return o


def fontes(inline):
    o = ""
    for peso, arq in ((400, "Poppins-Regular.ttf"), (500, "Poppins-Medium.ttf"), (700, "Poppins-Bold.ttf")):
        if inline:
            b = base64.b64encode(open(os.path.join(RAIZ, "src", "fonts", arq), "rb").read()).decode()
            src = f"url(data:font/ttf;base64,{b})"
        else:
            src = f"url(fonts/{arq})"
        o += f"@font-face{{font-family:Poppins;font-weight:{peso};src:{src} format('truetype');font-display:swap}}"
    return o


# ---------- Centro de conceitos (Dia 2): três estações com autocorreção ----------
CENTROS_CSS = """
.centros .ilhas{display:flex;flex-wrap:wrap;gap:10px;margin:8px 0 18px}
.centros .ilhas button{font:inherit;font-weight:700;font-size:15px;padding:10px 16px;border-radius:22px;border:2px solid var(--linha);background:#fff;color:var(--tinta);cursor:pointer}
.centros .ilhas button[aria-pressed=true]{background:var(--tinta);border-color:var(--tinta);color:#FBEEE5}
.est-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:10px 0 22px}
@media (max-width:760px){.est-cards{grid-template-columns:1fr}}
.est-card{display:flex;flex-direction:column;gap:6px;text-decoration:none;color:#FBEEE5;background:var(--tom);border-radius:16px;padding:18px 18px 16px;position:relative}
.est-card b{font-size:22px;color:#fff}.est-card i{font-style:normal;font-size:15px;opacity:.92}
.est-card .k{font-size:12px;letter-spacing:.14em;font-weight:700;opacity:.85}
.est-card .ok-selo{position:absolute;top:14px;right:14px;background:#fff;color:var(--tom);border-radius:14px;padding:2px 10px;font-size:13px;font-weight:700}
.est-topo{display:flex;align-items:center;gap:16px;flex-wrap:wrap;background:var(--tom);color:#FBEEE5;border-radius:16px;padding:18px 20px;margin:18px 0}
.est-topo .disco{width:58px;height:58px;border-radius:50%;background:rgba(255,255,255,.16);display:flex;align-items:center;justify-content:center;flex:none}
.est-topo h1{color:#fff;margin:0;font-size:28px}.est-topo p{margin:2px 0 0}
.est-topo .k{font-size:12px;letter-spacing:.14em;font-weight:700;opacity:.85}
.est-topo .ilha-nome{margin-left:auto;font-weight:700;background:rgba(255,255,255,.16);padding:6px 14px;border-radius:16px}
.parte{background:#fff;border-radius:16px;padding:18px 20px;margin:0 0 16px;border:1.5px solid var(--linha)}
.parte h2{font-size:21px;margin:0 0 2px}.parte .instr{margin:0 0 12px;color:var(--fraco);font-size:15px}
.it{padding:12px 0;border-top:1px solid #EFE8DD;line-height:1.9}.it:first-of-type{border-top:0}
.it .tit{display:block;font-weight:700;color:var(--tinta);line-height:1.4;margin-bottom:2px}
.it .lac{display:inline-block;margin:2px 4px;vertical-align:middle}
.it .lac small{display:block;font-size:12px;font-weight:700;letter-spacing:.1em;color:var(--fraco);line-height:1.2}
.it select{font:inherit;font-size:16px;font-weight:700;color:var(--tinta);padding:6px 10px;border-radius:10px;border:2px solid #D9CFC2;background:#FBF8F3;max-width:100%}
.it select.ok{border-color:#2E7D4F;background:#E8F4EC}.it select.erro{border-color:#C62828;background:#FCEBEA}
.it .resp{display:inline-block;margin-left:6px;font-size:14px;font-weight:700;color:#2E7D4F}
.it .porque{display:block;margin:6px 0 0;padding:8px 12px;border-left:4px solid var(--tom);background:#FAF7F1;font-size:15px;line-height:1.5;border-radius:0 10px 10px 0}
.it .porque[hidden]{display:none}
.linha-lac{display:flex;flex-wrap:wrap;gap:6px 18px;margin:6px 0 0}.linha-lac .lac{margin:0}
.historia{font-size:17px;background:#FAF7F1;border-radius:12px;padding:12px 16px;margin:0 0 6px}
.curva{width:100%;max-width:640px;height:auto;display:block;margin:4px auto 10px}
.acoes-c{display:flex;align-items:center;flex-wrap:wrap;gap:14px;margin:6px 0 16px}
.acoes-c .btn{width:auto}.placar{font-weight:700;color:var(--tinta);font-size:17px}
.festa{display:flex;align-items:center;gap:14px;background:#E8F4EC;border:2px solid #2E7D4F;border-radius:14px;padding:14px 18px;margin:0 0 16px;color:#1E5435;font-weight:700;font-size:18px}
.festa[hidden],.placar[hidden],.btn[hidden]{display:none!important}
.postit{background:#FBE7A1;border-radius:4px;padding:16px 18px;box-shadow:0 2px 0 #E8D27E;margin:6px 0 18px;transform:rotate(-.6deg);max-width:560px}
.postit b{display:block;font-size:12px;letter-spacing:.12em;color:#7A5A00}.postit p{margin:4px 0 0;font-size:18px;font-weight:700;color:var(--tinta);line-height:1.4}
.fonte-c{font-size:13px;color:var(--fraco);margin:0 0 20px}
.confete{position:fixed;inset:0;pointer-events:none;z-index:50}
"""


def centros_html():
    c = json.load(open(os.path.join(RAIZ, "src", "centros.json"), encoding="utf-8"))
    ilhas = ["ELEVATE", "Spokes de Dados e IA", "Adoção de IA", "Produtos Digitais"]
    k = lambda t: base64.b64encode(t.encode("utf-8")).decode()
    h = ('<div class="centros" data-centros><section data-hub>'
         '<section class="capa" style="--tom:#B04A1C"><p class="capa__k">DIA 2 · CENTRO DE CONCEITOS</p>'
         '<h1>Três lentes, <em>dos times às pessoas</em></h1><p class="capa__l">Cada estação traz uma lente: Rogers para os times, Satir e ADKAR para as pessoas. Na organização, a lente é o 7S do Dia 1. '
         'Resolvam em ilha, cliquem em <b>Corrigir</b> e confiram. Antes de trocar de estação, colem o post-it na folha da estação.</p></section>'
         '<section class="bloco bloco--abre"><h2>Qual é a sua <em>ilha</em>?</h2><div class="ilhas">'
         + "".join(f'<button type="button" data-ilha="{e(i)}" aria-pressed="false">{e(i)}</button>' for i in ilhas) +
         '</div><h2>Escolham a <em>estação</em> em que a ilha está</h2><div class="est-cards">')
    for s in c["estacoes"]:
        h += (f'<a class="est-card" href="#{s["id"]}" style="--tom:{s["cor"]}"><span class="k">ESTAÇÃO {s["n"]} · {e(s["nivel"].upper())}</span>'
              f'{icone(s["icone"], "#FFFFFF", 34, 1.6)}<b>{e(s["lente"])}</b><i>{e(s["modelo"])}</i><i>“{e(s["pergunta"])}”</i>'
              f'<span class="ok-selo" data-selo="{s["id"]}" hidden>Concluída</span></a>')
    h += ('</div><p class="placar">Estações concluídas neste aparelho: <span data-total>0 de 3</span></p>'
          '<p class="fonte-c">Oito minutos por estação. Ao sinal, a ilha passa para a próxima estação. As respostas ficam só neste aparelho.</p></section></section>')
    for s in c["estacoes"]:
        h += (f'<section class="bloco" id="est-{s["id"]}" data-estacao="{s["id"]}" style="--tom:{s["cor"]}" hidden>'
              f'<div class="est-topo"><span class="disco">{icone(s["icone"], "#FFFFFF", 32, 1.6)}</span>'
              f'<div><span class="k">ESTAÇÃO {s["n"]} · {e(s["nivel"].upper())} · OITO MINUTOS</span><h1>{e(s["lente"])}: {e(s["modelo"].lower() if s["id"] != "adkar" else s["modelo"].lower())}</h1>'
              f'<p>“{e(s["pergunta"])}”</p></div><span class="ilha-nome" data-ilha-nome></span></div>')
        if s.get("historia"):
            h += f'<p class="historia">{e(s["historia"])}</p>'
        for pt in s["partes"]:
            h += f'<div class="parte"><h2>{e(pt["titulo"])}</h2><p class="instr">{e(pt["instrucao"])}</p>'
            if pt.get("curva") == "rogers":
                import math
                X0, SD, BASE, ALT = 40, 95, 222, 160
                def px(z): return X0 + (z + 3) * SD
                def py(z): return BASE - ALT * math.exp(-z * z / 2)
                faixas = [(-3, -2, "#7A3414", "2,5%"), (-2, -1, "#B04A1C", "13,5%"), (-1, 0, "#E5662C", "34%"), (0, 1, "#C9A24D", "34%"), (1, 3, "#E3D3B0", "16%")]
                sv = ('<svg class="curva" viewBox="0 0 640 270" role="img" aria-label="Curva de adoção de Rogers com cinco segmentos numerados">'
                      f'<line x1="34" y1="{BASE}" x2="620" y2="{BASE}" stroke="#8D8377" stroke-width="1.5"/>')
                for i, (a, b, cor, pc) in enumerate(faixas):
                    zs = [a + (b - a) * t / 40 for t in range(41)]
                    pts = " ".join(f"{px(z):.1f},{py(z):.1f}" for z in zs)
                    sv += f'<polygon points="{px(a):.1f},{BASE} {pts} {px(b):.1f},{BASE}" fill="{cor}" stroke="#fff" stroke-width="1.5"/>'
                    zc = (a + b) / 2 if i not in (0, 4) else (a + b) / 2 + (0.35 if i == 0 else -0.45)
                    cy = min(py(zc) - 22, BASE - 30)
                    sv += (f'<circle cx="{px(zc):.1f}" cy="{cy:.1f}" r="14" fill="#2A211C"/>'
                           f'<text x="{px(zc):.1f}" y="{cy + 5:.1f}" text-anchor="middle" font-size="14" font-weight="700" fill="#fff" font-family="Poppins">{i + 1}</text>'
                           f'<text x="{px(zc):.1f}" y="{BASE + 22}" text-anchor="middle" font-size="14" font-weight="700" fill="#2A211C" font-family="Poppins">{pc}</text>')
                xc = px(-1)
                sv += (f'<line x1="{xc:.1f}" y1="{BASE}" x2="{xc:.1f}" y2="30" stroke="#2A211C" stroke-width="2" stroke-dasharray="5 5"/>'
                       f'<text x="{xc - 8:.1f}" y="26" text-anchor="end" font-size="13" font-weight="700" fill="#2A211C" font-family="Poppins">passagem crítica</text>'
                       f'<text x="610" y="{BASE + 44}" text-anchor="end" font-size="12" fill="#8D8377" font-family="Poppins">tempo de adoção</text></svg>')
                h += sv
            elif pt.get("curva"):
                pts = [(95, 140), (178, 152), (262, 224), (330, 200), (430, 125), (560, 92)]
                h += ('<svg class="curva" viewBox="0 0 640 260" role="img" aria-label="Curva de Satir com seis pontos numerados">'
                      '<line x1="34" y1="244" x2="620" y2="244" stroke="#8D8377" stroke-width="1.5"/><line x1="34" y1="244" x2="34" y2="40" stroke="#8D8377" stroke-width="1.5"/>'
                      '<text x="40" y="34" font-size="14" fill="#8D8377" font-family="Poppins">desempenho</text><text x="586" y="238" font-size="14" fill="#8D8377" font-family="Poppins">tempo</text>'
                      '<path d="M40,140 L150,140 C172,140 182,150 196,170 C214,198 236,226 262,226 C292,226 310,212 330,198 C372,168 400,140 440,121 C480,102 510,92 610,92" fill="none" stroke="#6B4A6E" stroke-width="4" stroke-linecap="round"/>'
                      + "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="#E5662C"/><text x="{x}" y="{y+5}" text-anchor="middle" font-size="15" font-weight="700" fill="#fff" font-family="Poppins">{i+1}</text>' for i, (x, y) in enumerate(pts))
                      + '</svg>')
            bancos = {b: sorted(v, key=lambda t: t.lower()) for b, v in pt["bancos"].items()}
            for it in pt["itens"]:
                h += '<div class="it">'
                if it.get("titulo"):
                    h += f'<span class="tit">{e(it["titulo"])}</span>'
                linha = ""
                for frag in it["partes"]:
                    if isinstance(frag, str):
                        h += e(frag)
                    else:
                        opts = "".join(f'<option>{e(o)}</option>' for o in bancos[frag.get("b", "_")])
                        rot = f'<small>{e(frag["rot"])}</small>' if frag.get("rot") else ""
                        sel = f'<span class="lac">{rot}<select data-k="{k(frag["r"])}" aria-label="{e(frag.get("rot", "Resposta"))}"><option value="">Escolha…</option>{opts}</select></span>'
                        if frag.get("rot"):
                            linha += sel
                        else:
                            h += sel
                if linha:
                    h += f'<span class="linha-lac">{linha}</span>'
                h += f'<span class="porque" data-porque hidden>{e(it["porque"])}</span></div>'
            h += '</div>'
        h += ('<div class="acoes-c"><button type="button" class="btn" data-corrigir>Corrigir</button>'
              '<span class="placar" data-placar hidden></span><button type="button" class="btn btn--sec" data-ver hidden>Ver as respostas</button></div>'
              f'<div class="festa" data-festa hidden>{icone("party-popper", "#1E5435", 34, 1.8)}<span>Tudo certo! Comemorem com a ilha, e partam para o post-it.</span></div>'
              f'<div class="postit"><b>ANTES DE TROCAR DE ESTAÇÃO · POST-IT NA FOLHA DA ESTAÇÃO</b><p>{e(s["postit"])}</p></div>'
              f'<p class="fonte-c">Fonte: {e(s["fonte"])}</p>'
              '<p><a class="btn btn--sec" href="#">Voltar às estações</a></p></section>')
    h += '</div>'
    return h


if PROF:
    MARCA = "data:image/png;base64," + base64.b64encode(open(os.path.join(RAIZ, "src", "logo-gt-mark.png"), "rb").read()).decode()
    corpo = ('<section class="capa" style="--tom:#E5662C"><p class="capa__k">VERSÃO DO PROFESSOR · EMBRAER · 14 E 15/12/2026</p>'
             '<h1>Lean Change <em>Management</em></h1><p class="capa__l">O mesmo workbook da turma, num arquivo único, para uso fora da internet. Não publicar.</p></section>')
    for enc in ENCONTROS:
        corpo += encontro_html(enc)
    os.makedirs(os.path.join(RAIZ, "professor"), exist_ok=True)
    VER = sys.argv[2] if len(sys.argv) > 2 else "v1"
    open(os.path.join(RAIZ, "professor", f"Embraer_LCM_Workbook-Professor_{VER}.html"), "w", encoding="utf-8").write(
        pagina(f"{TITULO} · Workbook · Versão do professor · {VER}", corpo, "prof", fontes(True)))
    print("professor ok")
else:
    MARCA = "logo-gt-mark.png"
    D = os.path.join(RAIZ, "docs")
    shutil.rmtree(D, ignore_errors=True); os.makedirs(os.path.join(D, "fonts"))
    for f in os.listdir(os.path.join(RAIZ, "src", "fonts")):
        shutil.copy(os.path.join(RAIZ, "src", "fonts", f), os.path.join(D, "fonts", f))
    shutil.copy(os.path.join(RAIZ, "src", "logo-gt-mark.png"), D)
    shutil.copytree(os.path.join(RAIZ, "src", "img"), os.path.join(D, "img"))
    open(os.path.join(D, ".nojekyll"), "w").close()
    F = fontes(False)
    for enc in ENCONTROS:
        open(os.path.join(D, f"e{enc['n']}.html"), "w", encoding="utf-8").write(
            pagina(f"{TITULO} · Workbook · Dia {enc['n']}", encontro_html(enc), f"e{enc['n']}", F))
    idx = ('<section class="capa capa--foto" style="--tom:#E5662C;--foto:url(img/capa.jpg)"><p class="capa__k">LEAN CHANGE MANAGEMENT COM LEGO SERIOUS PLAY · EMBRAER · 14 E 15 DE DEZEMBRO DE 2026</p>'
           '<h1>O seu workbook <em>da formação</em></h1><p class="capa__l">A teoria por trás de cada bloco, cases de empresas reais e, no fim de cada ponto, uma reflexão para firmar o conceito. '
           'As suas respostas ficam gravadas na sua página.</p></section>')
    idx += ('<section class="entrada" data-entrada hidden><div class="entrada__f"><div class="eyebrow" style="--tom:#E5662C"><span>ACESSO · A SUA PÁGINA</span><i></i></div>'
            '<h2>Entre com o seu <em>e-mail</em></h2>'
            '<form novalidate><label for="f-email"><b>E-mail corporativo</b></label><input id="f-email" name="email" type="email" autocomplete="email" required placeholder="nome@embraer.com.br">'
            '<label for="f-codigo"><b>Código de quatro números</b></label><input id="f-codigo" name="codigo" type="password" inputmode="numeric" pattern="[0-9]{4}" maxlength="4" autocomplete="current-password" required placeholder="••••">'
            '<label for="f-nome"><b>Nome, no primeiro acesso</b></label><input id="f-nome" name="nome" type="text" autocomplete="name" placeholder="Nome e sobrenome">'
            '<button class="btn btn--grande" type="submit">Abrir a minha página</button><p class="entrada__aviso" data-aviso aria-live="polite"></p></form></div>'
            '<ol class="entrada__passos">'
            f'<li><span class="disco" style="--tom:#B04A1C">{icone("mail")}</span><div><b>O e-mail corporativo</b><p>O mesmo endereço da inscrição na formação.</p></div></li>'
            f'<li><span class="disco" style="--tom:#2F6B6F">{icone("key-round")}</span><div><b>Um código seu</b><p>No primeiro acesso, você escolhe quatro números. Nos acessos seguintes, o mesmo código abre a sua página, em qualquer aparelho.</p></div></li>'
            f'<li><span class="disco" style="--tom:#4E6E8E">{icone("pen-line")}</span><div><b>As suas reflexões</b><p>Cada resposta é gravada assim que você escreve e fica disponível em qualquer aparelho.</p></div></li></ol></section>')
    idx += ('<section class="mapa-curso" data-mapa-curso><div class="mapa-curso__cab"><div><div class="eyebrow" style="--tom:#E5662C"><span>OS DOIS DIAS</span><i></i></div>'
            '<h2><span data-ola-bloco hidden>Olá, <span data-ola></span>. </span>O seu <em>caminho</em></h2>'
            '<p>Cada dia abre na data da formação. Leia o bloco depois de vivê-lo na sala e registre a reflexão no fim de cada ponto.</p></div>'
            f'<span class="rosa" aria-hidden="true">{icone("compass", "#C9A24D", 120, 1.1)}</span></div>'
            + caminho_html(0, True) +
            '<div class="cards3 cards3--claro"><div><b>Como usar</b><p>Na sala, a apostila acompanha as atividades. Aqui ficam a teoria, os cases e as reflexões de cada bloco, para ler no intervalo, à noite e depois da formação.</p></div>'
            '<div><b>Os cases</b><p>Empresas reais, de preferência do setor aeroespacial e da indústria, escolhidas pela ligação com os desafios trazidos pela turma.</p></div>'
            '<div><b>Reserva dos seus dados</b><p>As respostas ficam numa planilha privada, aberta apenas ao Gino Terentim, e na sua página, protegida pelo seu código. Use o papel das pessoas, e não o nome.</p></div></div>'
            f'<a class="cartao cartao--mentor" href="mentoria.html" style="--tom:#2A211C"><span class="disco" style="--tom:#E5662C">{icone("messages-square")}</span><span><span class="cartao__k">DÚVIDAS</span><b>Dúvidas para o Gino Terentim</b><i>Pergunte sobre o método e os conceitos; a resposta volta para a sua página e para o seu e-mail</i></span></a></section>')
    open(os.path.join(D, "index.html"), "w", encoding="utf-8").write(pagina(f"{TITULO} · Workbook digital", idx, "index", F))
    m = ('<section class="capa" style="--tom:#E5662C"><p class="capa__k">DÚVIDAS</p><h1>Dúvidas para o <em>Gino Terentim</em></h1>'
         '<p class="capa__l">Pergunte sobre o método e sobre os conceitos da formação. A dúvida chega ao Gino Terentim, e a resposta volta para a sua página do workbook e para o seu e-mail.</p></section>'
         '<section class="bloco bloco--abre"><div class="abas" role="tablist" aria-label="Dúvidas para o Gino Terentim">'
         f'<button type="button" class="aba" role="tab" id="aba-nova" aria-controls="painel-nova" aria-selected="true" data-aba="nova">{icone("message-square-plus", "currentColor", 22, 2)}Nova dúvida</button>'
         f'<button type="button" class="aba" role="tab" id="aba-enviadas" aria-controls="painel-enviadas" aria-selected="false" tabindex="-1" data-aba="enviadas">{icone("inbox", "currentColor", 22, 2)}Dúvidas enviadas<span class="selo-n" data-naolidas-aba hidden></span></button></div>'
         '<div class="aba__painel" role="tabpanel" id="painel-nova" aria-labelledby="aba-nova" data-painel-aba="nova">'
         '<h2>Como <em>perguntar</em></h2><ol class="passos">'
         '<li>Entre no workbook com o e-mail da inscrição e o seu código de quatro números.</li>'
         '<li>Em cada reflexão, use o botão <b>Perguntar ao Gino Terentim sobre este ponto</b>. Para uma dúvida geral, use o botão abaixo.</li>'
         '<li>A resposta aparece na aba <b>Dúvidas enviadas</b> e junto da atividade, e chega no seu e-mail. No menu, o item Mentoria mostra quantas respostas você ainda não leu.</li></ol>'
         + caixa_duvida("Dúvida geral", "Escrever uma dúvida geral") +
         '<div class="cards3"><div><b>Reserva</b><p>As dúvidas ficam na planilha privada da formação, aberta apenas ao Gino Terentim. Use o papel das pessoas, e não o nome, e mantenha fora do texto os dados reservados da sua organização.</p></div>'
         '<div><b>Uma boa pergunta</b><p>Traz o contexto, o que você já tentou e o ponto exato da dúvida.</p></div>'
         '<div><b>Prazo</b><p>As dúvidas ficam abertas até 29 de dezembro de 2026, duas semanas depois da formação.</p></div></div>'
         '<article class="regua"><h3>Exemplo de pergunta, apenas ilustrativo</h3><p>“Num experimento de adoção com uma área pequena, como escolher a medida sem depender de um sistema de relatórios? '
         'Na minha ilha, a ideia de contar acessos dividiu o grupo.”</p></article></div>'
         '<div class="aba__painel" role="tabpanel" id="painel-enviadas" aria-labelledby="aba-enviadas" data-painel-aba="enviadas" hidden>'
         '<h2>As suas <em>dúvidas</em></h2><p class="aba__nota">Cada resposta nova chega com o selo <b>Nova</b> e passa a constar como lida quando você abre esta aba.</p>'
         '<div class="duvidas__todas" data-duvidas-todas></div></div></section>')
    pn = ('<section class="capa" style="--tom:#2A211C"><p class="capa__k">ÁREA DO PROFESSOR</p><h1>Painel de <em>dúvidas</em></h1>'
          '<p class="capa__l">As dúvidas da equipe chegam aqui em tempo real. A resposta aparece no workbook do participante e vai para o e-mail dele.</p></section>'
          '<section class="bloco bloco--abre painel">'
          '<div class="painel__entrada" data-p-entrada><label class="duvidas__l">Chave do painel<input type="password" autocomplete="current-password" data-p-chave></label>'
          '<div class="duvidas__acoes"><button type="button" class="btn" data-p-entrar>Abrir o painel</button><button type="button" class="btn btn--sec" data-p-enviar-chave>Receber a chave no e-mail</button></div></div>'
          '<p class="duvidas__msg" data-p-msg aria-live="polite"></p>'
          '<div data-p-quadro hidden><div class="painel__topo"><div class="painel__n"><b data-p-ag>0</b><span>aguardando</span></div><div class="painel__n painel__n--ok"><b data-p-rp>0</b><span>respondidas</span></div>'
          '<div class="painel__f"><button type="button" class="chip-f" data-p-filtro="aguardando">Aguardando</button><button type="button" class="chip-f" data-p-filtro="respondidas">Respondidas</button><button type="button" class="chip-f" data-p-filtro="todas">Todas</button>'
          '<select data-p-enc><option value="0">Todos os encontros</option>' + '<option value="1">Dia 1</option><option value="2">Dia 2</option>' + '</select></div>'
          '<div class="painel__h"><span data-p-hora></span><button type="button" class="btn btn--sec" data-p-sair>Sair</button></div></div>'
          '<div data-p-lista></div></div></section>')
    open(os.path.join(D, "painel.html"), "w", encoding="utf-8").write(pagina(f"Painel de dúvidas · {TITULO}", pn, "painel", F, PAINEL_JS))
    open(os.path.join(D, "mentoria.html"), "w", encoding="utf-8").write(pagina(f"{TITULO} · Mentoria", m, "mentoria", F))
    CENTROS_JS = open(os.path.join(RAIZ, "src", "centros.js"), encoding="utf-8").read()
    open(os.path.join(D, "centros.html"), "w", encoding="utf-8").write(
        pagina(f"Centro de conceitos · {TITULO}", "<style>" + CENTROS_CSS + "</style>" + centros_html(), "centros", F, CENTROS_JS, n_enc=2))
    print("site ok")
