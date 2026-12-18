#!/usr/bin/env python3
"""Gera o site estático da Agiliza (v2) a partir deste arquivo.

Uso:
  python3 build.py            -> gera a versão de produção em ../  (links limpos: /supply/)
  python3 build.py --preview  -> gera em ../../v2_preview (links com index.html, para abrir localmente)

Edite os textos aqui e rode de novo. Não há dependências além do Python 3.
"""
import json, os, sys, shutil, datetime

PREVIEW = '--preview' in sys.argv
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.abspath(os.path.join(ROOT, '..', 'v2_preview')) if PREVIEW else ROOT
DOMAIN = 'https://agilizaconsultoria.com.br'
HOJE = '2026-12-18'
EMAIL = 'contato@agilizaconsultoria.com.br'

ORG = {
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Agiliza Consultoria e Gestão",
  "legalName": "Agiliza Consultoria e Gestão Ltda.",
  "taxID": "44.167.060/0001-79",
  "foundingDate": "2021-11-09",
  "url": DOMAIN + "/",
  "logo": DOMAIN + "/assets/img/logo.png",
  "email": EMAIL,
  "address": {"@type": "PostalAddress", "addressLocality": "São Luís", "addressRegion": "MA", "addressCountry": "BR"},
  "areaServed": "BR"
}

# ---------- ícones (SVG em linha, traço) ----------
def ic(path, size=24):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{path}</svg>'
I = {
 'gov': ic('<path d="M3 10 12 4l9 6"/><path d="M5 10v9M9.5 10v9M14.5 10v9M19 10v9M3 21h18"/>'),
 'supply': ic('<path d="M3 8 12 3l9 5v8l-9 5-9-5z"/><path d="m3 8 9 5 9-5M12 13v8"/>'),
 'search': ic('<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>'),
 'people': ic('<circle cx="8" cy="9" r="3"/><circle cx="17" cy="10" r="2.5"/><path d="M3 19c.8-3 2.8-4.5 5-4.5s4.2 1.5 5 4.5M14 18.5c.5-2 1.7-3 3-3s2.5 1 3 3"/>'),
 'compare': ic('<path d="M5 20V10M12 20V4M19 20v-7"/>'),
 'track': ic('<path d="M4 12a8 8 0 1 0 2.3-5.7"/><path d="M4 4v4h4"/><path d="M12 8v4l3 2"/>'),
 'method': ic('<path d="M4 6h16M4 12h10M4 18h7"/><circle cx="18" cy="16" r="3"/>'),
 'shield': ic('<path d="M12 3 5 6v6c0 4.4 3 7.9 7 9 4-1.1 7-4.6 7-9V6z"/><path d="m9 12 2 2 4-4"/>'),
 'tech': ic('<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/><path d="m8 10 2 2 4-4"/>'),
 'lock': ic('<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>'),
 'eye': ic('<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'),
 'msg': ic('<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>'),
 'doc': ic('<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>'),
 'check': ic('<path d="m5 12 4.5 4.5L19 7"/>'),
 'menu': ic('<path d="M4 7h16M4 12h16M4 17h16"/>', 26),
}

# ---------- navegação ----------
NAV = [('gov-digital','Gov Digital'),('supply','Supply'),('como-trabalhamos','Como trabalhamos'),('sobre','Sobre'),('governanca','Governança')]

def rel(depth):
    return '../' * depth

def link(slug, depth):
    """Link interno para a página slug ('' = início)."""
    base = rel(depth)
    if slug == '':
        return base + ('index.html' if PREVIEW else '') or './'
    return f"{base}{slug}/" + ('index.html' if PREVIEW else '')

def header(cur, depth):
    items = ''.join(
        f'<li><a href="{link(s, depth)}"{" aria-current=\"page\"" if s == cur else ""}>{t}</a></li>' for s, t in NAV)
    cta = f'<li class="nav-cta"><a href="{link("contato", depth)}"{" aria-current=\"page\"" if cur == "contato" else ""}>Contato</a></li>'
    home = link('', depth) or './'
    return f'''<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="site-header">
 <div class="wrap bar">
  <a class="brand" href="{home}" aria-label="Agiliza Consultoria e Gestão, página inicial"><img src="{rel(depth)}assets/img/logo_branca.png" alt="Agiliza Consultoria e Gestão" width="241" height="46"></a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" aria-label="Abrir menu">{I['menu']}</button>
  <nav class="nav" id="menu" aria-label="Principal"><ul>{items}{cta}</ul></nav>
 </div>
</header>'''

def footer(depth):
    L = lambda s: link(s, depth)
    return f'''<footer class="site-footer">
 <div class="wrap">
  <div class="foot">
   <div>
    <img src="{rel(depth)}assets/img/logo_branca.png" alt="Agiliza Consultoria e Gestão" width="220" height="42" loading="lazy">
    <address>Agiliza Consultoria e Gestão Ltda.<br>CNPJ 44.167.060/0001-79<br>São Luís – MA · desde 2021</address>
   </div>
   <div><h2>Frentes</h2><ul><li><a href="{L('gov-digital')}">Agiliza Gov Digital</a></li><li><a href="{L('supply')}">Agiliza Supply</a></li><li><a href="{L('como-trabalhamos')}">Como trabalhamos</a></li></ul></div>
   <div><h2>Públicos</h2><ul><li><a href="{L('para-compradores')}">Para compradores</a></li><li><a href="{L('para-fornecedores')}">Para fornecedores</a></li><li><a href="{L('sobre')}#dados-cadastrais">Dados cadastrais</a></li></ul></div>
   <div><h2>Institucional</h2><ul><li><a href="{L('governanca')}">Governança e integridade</a></li><li><a href="{L('privacidade')}">Política de privacidade</a></li><li><a href="{L('canal-de-relato')}">Canal de relato</a></li><li><a href="{L('contato')}">Contato</a></li></ul></div>
  </div>
  <div class="legal"><span>© 2026 Agiliza Consultoria e Gestão Ltda. Todos os direitos reservados.</span><span>Este site não usa cookies de rastreamento nem pixels de publicidade.</span></div>
 </div>
</footer>'''

def crumbs(title, depth):
    return f'<nav class="crumbs" aria-label="Trilha de navegação"><ol><li><a href="{link("", depth) or "./"}">Início</a></li><li aria-current="page">{title}</li></ol></nav>'

def page_head(title, lead, depth, kicker=''):
    k = f'<span class="kicker">{kicker}</span>' if kicker else ''
    return f'<section class="page-head dark"><div class="wrap">{crumbs(title, depth)}{k}<h1>{title}</h1><p class="lead">{lead}</p></div></section>'

def doc(slug, title, desc, body, depth, cur=None, ld_extra=None):
    url = DOMAIN + '/' + (slug + '/' if slug else '')
    full = title if slug == '' else f'{title} | Agiliza Consultoria e Gestão'
    ld = [ORG] + ([ld_extra] if ld_extra else [])
    r = rel(depth)
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#022c44">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Agiliza Consultoria e Gestão">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/assets/img/og-agiliza.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="{r}assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="{r}assets/img/favicon-180.png">
<link rel="preload" href="{r}assets/fonts/fira-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/fira-sans-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/site.css">
<script type="application/ld+json">{json.dumps(ld if len(ld)>1 else ORG, ensure_ascii=False)}</script>
</head>
<body>
{header(cur if cur is not None else slug, depth)}
<main id="conteudo" tabindex="-1">
{body}
</main>
{footer(depth)}
<script src="{r}assets/js/site.js" defer></script>
</body>
</html>
'''

def faq(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

def faq_ld(items):
    import re
    clean = lambda s: re.sub('<[^>]+>', '', s)
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": clean(q), "acceptedAnswer": {"@type": "Answer", "text": clean(a)}} for q, a in items]}

HERO_ART = '''<svg class="hero-art" viewBox="0 0 560 500" role="img" aria-labelledby="art-t">
 <title id="art-t">Ilustração: uma demanda à esquerda e fornecedores à direita, ligados por uma lupa com sinal de confirmação</title>
 <defs>
  <linearGradient id="ga" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2b8bb5"/><stop offset="1" stop-color="#1b6488"/></linearGradient>
  <linearGradient id="gb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#227aa0"/><stop offset="1" stop-color="#6ec0b1"/></linearGradient>
 </defs>
 <circle cx="290" cy="245" r="215" fill="#05344f"/>
 <circle cx="290" cy="245" r="150" fill="#073e5c" opacity=".6"/>
 <!-- linha de rastreabilidade -->
 <path d="M120 250 C190 250 200 250 290 250 S400 160 470 160 M290 250 S400 250 470 250 M290 250 S400 340 470 340" fill="none" stroke="url(#gb)" stroke-width="4" stroke-dasharray="2 10" stroke-linecap="round"/>
 <!-- demanda (documento) -->
 <g transform="translate(40 168)">
  <rect x="5" y="8" width="120" height="160" rx="12" fill="#011d2d" opacity=".5"/>
  <rect width="120" height="160" rx="12" fill="#f4f9fb"/>
  <rect x="16" y="18" width="62" height="10" rx="5" fill="#227aa0"/>
  <rect x="16" y="42" width="88" height="7" rx="3.5" fill="#c9dce4"/>
  <rect x="16" y="57" width="76" height="7" rx="3.5" fill="#c9dce4"/>
  <rect x="16" y="72" width="82" height="7" rx="3.5" fill="#c9dce4"/>
  <rect x="16" y="98" width="40" height="40" rx="8" fill="#e4f4f0"/>
  <path d="m26 118 7 7 13-15" fill="none" stroke="#2b7f71" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
 </g>
 <!-- fornecedores -->
 <g fill="#6ec0b1"><circle cx="478" cy="160" r="26"/><circle cx="478" cy="250" r="26"/><circle cx="478" cy="340" r="26"/></g>
 <g fill="none" stroke="#022c44" stroke-width="3.5" stroke-linejoin="round">
  <path d="M466 166v-10l12-7 12 7v10l-12 7z"/><path d="M466 256v-10l12-7 12 7v10l-12 7z"/><path d="M466 346v-10l12-7 12 7v10l-12 7z"/>
 </g>
 <!-- lupa -->
 <path d="M352 318 L404 370" stroke="#0a2a3d" stroke-width="34" stroke-linecap="round" opacity=".45" transform="translate(6 8)"/>
 <path d="M348 314 L400 366" stroke="url(#ga)" stroke-width="30" stroke-linecap="round"/>
 <circle cx="290" cy="250" r="88" fill="#022c44" opacity=".75"/>
 <circle cx="290" cy="250" r="88" fill="none" stroke="url(#ga)" stroke-width="26"/>
 <path d="M222 205 A88 88 0 0 1 300 163" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="5" stroke-linecap="round"/>
 <path d="M250 252 L280 280 L338 210" fill="none" stroke="#6ec0b1" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''

def steps(depth, soft=False):
    data = [
     ('search','Entender a demanda','Quem compra, o que precisa, em que quantidade e em que prazo. A necessidade vem antes de qualquer fornecedor.',['fonte','data']),
     ('people','Identificar fornecedores','Busca de fornecedores compatíveis com a necessidade, com atenção à documentação e à capacidade de atendimento.',['fonte','evidência']),
     ('compare','Comparar condições verificáveis','Condições lado a lado, cada uma com sua origem e sua validade. O que não pode ser verificado não entra na comparação.',['fonte','data','evidência']),
     ('track','Acompanhar as etapas','Cada passo fica registrado, para que se saiba o que foi feito, quando e com base em quê.',['data','evidência']),
    ]
    lis = ''.join(f'<li class="step"><div class="dot">{I[i]}</div><div><span class="n">Etapa {n+1}</span><h3>{t}</h3><p>{d}</p><div class="trace" aria-label="Registro mantido">{"".join(f"<span>{x}</span>" for x in tr)}</div></div></li>' for n,(i,t,d,tr) in enumerate(data))
    return f'<ol class="steps">{lis}</ol>'

def form_contato(depth, relato=False):
    if relato:
        return f'''<form class="form" data-mailto data-subject="Relato de integridade" novalidate>
 <div class="full"><label for="r-tipo">Tipo de relato</label><select id="r-tipo" data-label="Tipo"><option>Conduta antiética</option><option>Conflito de interesses</option><option>Fraude ou irregularidade</option><option>Privacidade e dados pessoais</option><option>Outro</option></select></div>
 <div class="full"><label for="r-texto">Descreva o que aconteceu <span class="hint">(fatos, datas, envolvidos, como soube)</span></label><textarea id="r-texto" data-label="Relato" required></textarea></div>
 <div><label for="r-nome">Nome <span class="hint">(opcional)</span></label><input id="r-nome" autocomplete="name" data-label="Nome"></div>
 <div><label for="r-mail">E-mail para retorno <span class="hint">(opcional)</span></label><input id="r-mail" type="email" autocomplete="email" data-label="E-mail"></div>
 <div class="full"><button class="btn btn-blue" type="submit">Preparar relato no meu e-mail</button></div>
 <p class="status" role="status" tabindex="-1" hidden></p>
</form>'''
    return f'''<form class="form" data-mailto data-subject="Contato pelo site" novalidate>
 <fieldset class="full"><legend>Você é</legend><div class="radios">
  <label><input type="radio" name="perfil" value="Comprador" data-label="Perfil" checked> Comprador</label>
  <label><input type="radio" name="perfil" value="Fornecedor" data-label="Perfil"> Fornecedor</label>
  <label><input type="radio" name="perfil" value="Órgão público" data-label="Perfil"> Órgão público</label>
  <label><input type="radio" name="perfil" value="Plataforma de cadastro" data-label="Perfil"> Plataforma de cadastro</label>
 </div></fieldset>
 <div><label for="c-nome">Nome</label><input id="c-nome" autocomplete="name" required data-label="Nome"></div>
 <div><label for="c-org">Empresa ou órgão</label><input id="c-org" autocomplete="organization" data-label="Organização"></div>
 <div class="full"><label for="c-mail">E-mail</label><input id="c-mail" type="email" autocomplete="email" required data-label="E-mail"></div>
 <div class="full"><label for="c-msg">Mensagem</label><textarea id="c-msg" required data-label="Mensagem"></textarea></div>
 <label class="agree full"><input type="checkbox" id="c-ok" required> Li a <a href="{link('privacidade', depth)}">política de privacidade</a> e concordo com o uso destes dados apenas para responder a este contato.</label>
 <div class="full"><button class="btn btn-blue" type="submit">Preparar mensagem no meu e-mail</button></div>
 <p class="status" role="status" tabindex="-1" hidden></p>
</form>'''

PAGES = []
def add(slug, title, desc, body, cur=None, ld=None):
    PAGES.append((slug, title, desc, body, cur, ld))

# ================= INÍCIO =================
D = 0
FAQ_HOME = [
 ('A Agiliza é um portal de licitações ou um órgão público?','Não. A Agiliza é uma empresa privada de consultoria e gestão. Usamos dados oficiais, como o Portal Nacional de Contratações Públicas, como fonte de pesquisa, mas não somos portal, órgão público nem escritório de advocacia.'),
 ('A Agiliza vende produtos por este site?','Não. Este site é institucional. Não há loja, catálogo, preços nem contratação online. As frentes estão em estruturação, e novos canais serão informados aqui.'),
 ('O que significa "orientado pela demanda"?','Significa começar pela necessidade real de quem compra e só então procurar quem fornece. Assim não há catálogo inventado nem estoque parado esperando cliente.'),
 ('Como a Agiliza trata os dados pessoais?','Coletamos o mínimo necessário, apenas para responder a quem nos procura, conforme a Lei Geral de Proteção de Dados. O site não usa cookies de rastreamento. Veja a política de privacidade.'),
]
add('', 'Agiliza Consultoria e Gestão | Da necessidade à solução',
 'Consultoria e gestão em compras públicas e corporativas, orientada pela demanda, com método, integridade e tecnologia. São Luís – MA, desde 2021.',
 f'''<section class="hero">
 <div class="wrap">
  <div>
   <span class="kicker">Consultoria e gestão em compras</span>
   <h1>Da necessidade à solução.</h1>
   <p class="lead">Primeiro entendemos quem compra e o que precisa; depois buscamos quem fornece. Cada etapa com fonte, data e evidência.</p>
   <div class="doors">
    <a class="door door-a" href="{link('para-compradores',D)}"><b>Sou comprador</b><span>Como tratamos uma necessidade de compra</span></a>
    <a class="door door-b" href="{link('para-fornecedores',D)}"><b>Sou fornecedor</b><span>Qual é o papel do fornecedor no método</span></a>
   </div>
   <p class="gov-link">Atua em compras públicas? <a href="{link('gov-digital',D)}">Conheça a Agiliza Gov Digital</a></p>
  </div>
  {HERO_ART}
 </div>
</section>
<section class="idbar" aria-label="Identificação da empresa">
 <div class="wrap">
  <div><b>Agiliza Consultoria e Gestão Ltda.</b>razão social</div>
  <div><b>44.167.060/0001-79</b>CNPJ</div>
  <div><b>São Luís – MA</b>sede</div>
  <div><b>Desde 2021</b>fundação</div>
 </div>
</section>
<section class="section">
 <div class="wrap">
  <div class="head"><span class="kicker">Duas frentes</span><h2>Dois públicos, um mesmo método</h2><p class="lead">A Agiliza atua em duas frentes, e somente duas. Cada uma tem o seu público e a sua linguagem.</p></div>
  <div class="grid-2">
   <a class="card card-link" href="{link('gov-digital',D)}" style="text-decoration:none;color:inherit">
    <div class="icon">{I['gov']}</div>
    <p class="aud">Para gestores e equipes de compras de órgãos públicos</p>
    <h3>Agiliza Gov Digital</h3>
    <p>Atuação orientada às contratações públicas federais de soluções que podem ser entregues de forma digital ou remota. Pesquisa baseada em planos de contratação, editais e termos de referência publicados.</p>
    <span class="more">Conhecer a frente Gov Digital</span>
   </a>
   <a class="card card-link" href="{link('supply',D)}" style="text-decoration:none;color:inherit">
    <div class="icon teal">{I['supply']}</div>
    <p class="aud">Para compradores corporativos e fornecedores</p>
    <h3>Agiliza Supply</h3>
    <p>Fornecimento corporativo entre empresas, orientado pela demanda. A necessidade do comprador vem antes da busca de fornecedores, com qualificação e comparação de condições verificáveis.</p>
    <span class="more">Conhecer a frente Supply</span>
   </a>
  </div>
 </div>
</section>
<section class="section soft">
 <div class="wrap">
  <div class="head"><span class="kicker">Como trabalhamos</span><h2>Um método com registro em cada etapa</h2><p class="lead">O trabalho é orientado por fonte, data e evidência. O que não pode ser verificado não vira afirmação.</p></div>
  {steps(D)}
  <p style="margin-top:var(--s6)"><a class="more" href="{link('como-trabalhamos',D)}">Ver o método em detalhe</a></p>
 </div>
</section>
<section class="section">
 <div class="wrap">
  <div class="head"><span class="kicker">Pilares</span><h2>Método, integridade e tecnologia</h2></div>
  <div class="grid-3">
   <div class="pillar"><h3>Método</h3><p>Etapas claras, da necessidade à solução, sempre com a origem de cada informação.</p></div>
   <div class="pillar"><h3>Integridade</h3><p>Sem conflito de interesses, sem vantagens indevidas e com respeito às regras de cada contratação.</p></div>
   <div class="pillar"><h3>Tecnologia</h3><p>Pesquisa em dados oficiais e registros organizados, com revisão humana do que é produzido com apoio de inteligência artificial.</p></div>
  </div>
 </div>
</section>
<section class="section dark">
 <div class="wrap">
  <div class="head"><span class="kicker">Governança</span><h2>Privacidade, transparência e integridade</h2><p class="lead">Regras claras fazem parte da proposta, não do rodapé.</p></div>
  <div class="grid-3">
   <a class="card card-link" href="{link('privacidade',D)}" style="text-decoration:none"><div class="icon">{I['lock']}</div><h3>Privacidade</h3><p>Dados mínimos, finalidade definida e nenhum cookie de rastreamento.</p><span class="more">Política de privacidade</span></a>
   <a class="card card-link" href="{link('governanca',D)}" style="text-decoration:none"><div class="icon">{I['eye']}</div><h3>Transparência</h3><p>Identificação empresarial completa e compromisso com fontes verificáveis.</p><span class="more">Governança e integridade</span></a>
   <a class="card card-link" href="{link('canal-de-relato',D)}" style="text-decoration:none"><div class="icon">{I['shield']}</div><h3>Integridade</h3><p>Um canal para relatar condutas contrárias aos nossos compromissos.</p><span class="more">Canal de relato</span></a>
  </div>
 </div>
</section>
<section class="section">
 <div class="wrap split">
  <div><span class="kicker">Perguntas frequentes</span><h2>O que é bom saber</h2><p class="lead">Respostas curtas sobre o que a Agiliza é, e o que ainda não é.</p></div>
  {faq(FAQ_HOME)}
 </div>
</section>''', ld=faq_ld(FAQ_HOME))

# ================= GOV DIGITAL =================
D = 1
FAQ_GOV = [
 ('A Agiliza Gov Digital oferece assessoria jurídica?','Não. A Agiliza não presta assessoria jurídica nem representa órgãos ou licitantes. A frente atua com pesquisa, organização de informações e preparação documental.'),
 ('Qual é a área de atuação?','O escopo inicial é o Maranhão. Qualquer ampliação territorial depende de aprovação interna específica e será informada neste site.'),
 ('As áreas listadas são um catálogo?','Não. Software, licenciamento, nuvem, capacitação a distância e conteúdo digital aparecem como exemplos de áreas de interesse e pesquisa. Não há catálogo disponível.'),
]
add('gov-digital','Agiliza Gov Digital',
 'Frente da Agiliza orientada às contratações públicas federais de soluções entregáveis digitalmente ou de forma remota, com pesquisa em dados oficiais. Escopo inicial: Maranhão.',
 page_head('Agiliza Gov Digital','Atuação orientada às demandas de contratações públicas federais de soluções que podem ser entregues de forma digital ou remota.',D,'Para gestores e equipes de compras') + f'''
<section class="section">
 <div class="wrap split">
  <div class="prose">
   <h2>O que é a frente Gov Digital</h2>
   <p>A Agiliza Gov Digital acompanha as necessidades de órgãos públicos federais a partir do que eles mesmos publicam: planos de contratações anuais, editais, termos de referência e demais documentos oficiais.</p>
   <p>O foco está em soluções que podem ser entregues sem presença física contínua, o que reduz custos logísticos e amplia a eficiência da contratação.</p>
   <h2>Como a pesquisa é feita</h2>
   <ul class="ticks">
    <li>Leitura do Plano de Contratações Anual (PCA) dos órgãos</li>
    <li>Acompanhamento das publicações no Portal Nacional de Contratações Públicas (PNCP)</li>
    <li>Leitura de editais, termos de referência e anexos</li>
    <li>Distinção clara entre publicação, homologação, contrato e oportunidade aberta</li>
    <li>Observância da Lei nº 14.133/2021 e das regras de cada edital</li>
   </ul>
   <h2>Áreas de interesse e pesquisa</h2>
   <p>Exemplos de áreas acompanhadas, sem constituir catálogo nem oferta:</p>
   <ul class="chips"><li>Software</li><li>Licenciamento</li><li>Serviços em nuvem</li><li>Capacitação a distância (EAD)</li><li>Conteúdo digital</li></ul>
   <h2>O que a Agiliza não é</h2>
   <p>Não somos portal de licitações, órgão público, escritório de advocacia nem empresa de assessoria jurídica. Não operamos robôs de lances.</p>
  </div>
  <aside class="aside">
   <div class="card">
    <div class="icon">{I['gov']}</div>
    <h3>Escopo atual</h3>
    <dl class="facts"><dt>Esfera</dt><dd>Federal</dd><dt>Região inicial</dt><dd>Maranhão</dd><dt>Entrega</dt><dd>Digital ou remota</dd><dt>Base legal</dt><dd>Lei 14.133/2021</dd></dl>
    <p style="margin-top:var(--s4)">Ampliações dependem de aprovação específica.</p>
    <a class="more" href="{link('como-trabalhamos',D)}">Ver o método</a>
   </div>
  </aside>
 </div>
</section>
<section class="section soft"><div class="wrap split"><div><h2>Perguntas frequentes</h2></div>{faq(FAQ_GOV)}</div></section>''', ld=faq_ld(FAQ_GOV))

# ================= SUPPLY =================
FAQ_SUP = [
 ('A Agiliza Supply é um marketplace ou loja virtual?','Não, nesta fase. Não há loja, catálogo, preços publicados nem contratação online.'),
 ('A Agiliza revende ou intermedeia?','O formato de atuação, revenda ou intermediação, depende de avaliação jurídica, tributária, contábil e contratual, e será informado com clareza antes de qualquer operação.'),
 ('Como acompanhar a abertura dos canais?','Os canais institucionais serão anunciados neste site. Enquanto isso, a página de contato mostra a situação do e-mail institucional.'),
]
add('supply','Agiliza Supply',
 'Frente da Agiliza de fornecimento corporativo B2B orientado pela demanda: a necessidade do comprador vem antes da busca de fornecedores, com qualificação e comparação de condições verificáveis.',
 page_head('Agiliza Supply','Fornecimento corporativo entre empresas, orientado pela demanda: a necessidade do comprador antecede a busca de fornecedores.',D,'Para compradores e fornecedores') + f'''
<section class="section">
 <div class="wrap">
  <h2 class="sr-only">Os dois lados da frente Supply</h2>
  <div class="grid-2">
   <div class="card"><div class="icon teal">{I['search']}</div><p class="aud">Comprador corporativo</p><h3>A necessidade vem primeiro</h3><p>Entender o que a empresa precisa, com especificação, quantidade, prazo e local, é o ponto de partida. Só depois começa a busca de fornecedores.</p><a class="more" href="{link('para-compradores',D)}">Jornada do comprador</a></div>
   <div class="card"><div class="icon teal">{I['people']}</div><p class="aud">Fornecedor</p><h3>Qualificação com critérios claros</h3><p>Fornecedores são identificados conforme a demanda e avaliados por documentação, capacidade de atendimento e condições verificáveis.</p><a class="more" href="{link('para-fornecedores',D)}">Jornada do fornecedor</a></div>
  </div>
 </div>
</section>
<section class="section soft">
 <div class="wrap split">
  <div class="prose">
   <h2>Princípios da frente Supply</h2>
   <ul class="ticks">
    <li>Sem catálogo prévio: o que se busca nasce da demanda</li>
    <li>Sem estoque especulativo</li>
    <li>Condições comparadas com origem e validade</li>
    <li>Registro de cada etapa, do pedido ao acompanhamento</li>
   </ul>
  </div>
  <div class="note"><p><strong>Estágio atual.</strong> A frente Supply está em estruturação. Não há loja, preços publicados nem contratação por este site. O formato de atuação será definido após as avaliações necessárias e informado aqui.</p></div>
 </div>
</section>
<section class="section"><div class="wrap split"><div><h2>Perguntas frequentes</h2></div>{faq(FAQ_SUP)}</div></section>''', ld=faq_ld(FAQ_SUP))

# ================= COMPRADORES =================
add('para-compradores','Para compradores',
 'Como a Agiliza trata uma necessidade de compra corporativa: demanda antes do fornecedor, análise de condições verificáveis e rastreabilidade de cada etapa.',
 page_head('Para compradores','O modelo de fornecimento orientado pela demanda, explicado para quem compra.',D,'Sou comprador') + f'''
<section class="section">
 <div class="wrap split">
  <div class="prose">
   <h2>Por que começar pela necessidade</h2>
   <p>Quando a busca começa pelo fornecedor, a compra tende a se adaptar ao que já está disponível. Começando pela necessidade, a especificação conduz a busca, e a comparação passa a ser feita sobre o que realmente importa.</p>
   <h2>Como se organiza a análise de condições</h2>
   <ul class="ticks">
    <li>Especificação acordada antes da busca</li>
    <li>Condições de cada fornecedor registradas com origem e validade</li>
    <li>Comparação apenas entre condições verificáveis</li>
    <li>Diferença clara entre preço público, proposta comercial e simulação</li>
   </ul>
   <h2>Rastreabilidade</h2>
   <p>Cada informação usada na análise guarda sua fonte, a data em que foi obtida e a evidência correspondente. Assim é possível revisar qualquer decisão depois.</p>
  </div>
  <aside class="aside"><div class="note"><p><strong>Nesta fase</strong>, a Agiliza não recebe pedidos de cotação nem realiza vendas por este site. Os canais serão informados aqui quando estiverem disponíveis.</p></div>
  <p style="margin-top:var(--s5)"><a class="more" href="{link('supply',D)}">Conhecer a frente Supply</a></p></aside>
 </div>
</section>''', cur='supply')

# ================= FORNECEDORES =================
add('para-fornecedores','Para fornecedores',
 'O papel do fornecedor no método da Agiliza: documentação empresarial, critérios gerais de qualificação e como acompanhar a abertura dos canais institucionais.',
 page_head('Para fornecedores','O papel do fornecedor no método da Agiliza e os critérios gerais de qualificação.',D,'Sou fornecedor') + f'''
<section class="section">
 <div class="wrap split">
  <div class="prose">
   <h2>O papel do fornecedor</h2>
   <p>No método da Agiliza, o fornecedor é procurado a partir de uma demanda concreta. Por isso, conta mais a aderência à necessidade e a qualidade da informação apresentada do que a extensão de um portfólio.</p>
   <h2>Documentação empresarial</h2>
   <p>Manter a documentação em dia é o que permite uma qualificação rápida e segura. Em geral, são observados:</p>
   <ul class="ticks">
    <li>Inscrição no CNPJ e atos constitutivos atualizados</li>
    <li>Regularidade fiscal federal, estadual e municipal</li>
    <li>Regularidade com o FGTS e certidão trabalhista</li>
    <li>Capacidade de emitir nota fiscal compatível com o fornecimento</li>
   </ul>
   <h2>Critérios gerais de qualificação</h2>
   <ul class="ticks">
    <li>Aderência à especificação da demanda</li>
    <li>Capacidade de atendimento e área de cobertura</li>
    <li>Condições comerciais claras, com validade definida</li>
    <li>Garantia, suporte e pós-venda, quando aplicáveis</li>
   </ul>
  </div>
  <aside class="aside"><div class="note"><p><strong>Como acompanhar.</strong> Ainda não há cadastro de fornecedores pelo site. A abertura dos canais institucionais será informada nesta página.</p></div></aside>
 </div>
</section>''', cur='supply')

# ================= COMO TRABALHAMOS =================
add('como-trabalhamos','Como trabalhamos',
 'O método da Agiliza em quatro etapas: entender a demanda, identificar fornecedores, comparar condições verificáveis e acompanhar as etapas, com fonte, data e evidência.',
 page_head('Como trabalhamos','Quatro etapas, com fonte, data e evidência registradas em cada uma.',D,'Método') + f'''
<section class="section soft"><div class="wrap"><h2 class="sr-only">As quatro etapas</h2>{steps(D)}</div></section>
<section class="section">
 <div class="wrap"><div class="head"><h2>O que registramos em cada etapa</h2></div></div>
 <div class="wrap grid-3">
  <div class="pillar"><h3>Fonte</h3><p>De onde veio a informação: documento oficial, publicação, proposta ou pesquisa própria.</p></div>
  <div class="pillar"><h3>Data</h3><p>Quando a informação foi obtida. Condições mudam, e a data mostra se ainda valem.</p></div>
  <div class="pillar"><h3>Evidência</h3><p>O registro que comprova a informação e permite que qualquer pessoa a confira.</p></div>
 </div>
</section>
<section class="section soft">
 <div class="wrap prose">
  <h2>Como classificamos as informações</h2>
  <p>Toda informação de trabalho recebe uma marca de situação:</p>
  <ul class="ticks"><li><strong>Confirmada</strong>: lida na fonte oficial ou documento original</li><li><strong>Estimada</strong>: obtida por regra ou cálculo declarado</li><li><strong>Proposta</strong>: sugestão ainda sem aprovação</li><li><strong>Bloqueada</strong>: depende de acesso, autorização ou verificação</li></ul>
 </div>
</section>''')

# ================= SOBRE =================
add('sobre','Sobre a Agiliza',
 'Agiliza Consultoria e Gestão Ltda., CNPJ 44.167.060/0001-79, São Luís – MA, fundada em 2021. Missão, pilares e dados cadastrais.',
 page_head('Sobre a Agiliza','Uma empresa enxuta e digital, de São Luís para as compras públicas e corporativas.',D,'Institucional') + f'''
<section class="section">
 <div class="wrap split">
  <div class="prose">
   <h2>Nossa história</h2>
   <p>A Agiliza nasceu em São Luís, em 2021, para preparar documentos e prestar apoio administrativo especializado. Hoje reorganiza essa experiência em duas frentes dedicadas a compras: Gov Digital e Supply.</p>
   <h2>Missão</h2>
   <p>Ligar necessidades reais de compra a soluções adequadas, com método, integridade e tecnologia.</p>
   <h2>Pilares</h2>
   <ul class="ticks"><li><strong>Método</strong>: da necessidade à solução, com registro em cada etapa</li><li><strong>Integridade</strong>: regras claras e respeito às normas de cada contratação</li><li><strong>Tecnologia</strong>: dados oficiais e registros organizados, com revisão humana</li></ul>
  </div>
  <aside class="aside" id="dados-cadastrais">
   <div class="card">
    <h2 style="font-size:var(--t-xl)">Dados cadastrais</h2>
    <dl class="facts">
     <dt>Razão social</dt><dd>Agiliza Consultoria e Gestão Ltda.</dd>
     <dt>Nome fantasia</dt><dd>Agiliza Consultoria e Gestão</dd>
     <dt>CNPJ</dt><dd>44.167.060/0001-79</dd>
     <dt>Natureza jurídica</dt><dd>Sociedade empresária limitada</dd>
     <dt>Porte</dt><dd>Microempresa</dd>
     <dt>Fundação</dt><dd>9 de novembro de 2021</dd>
     <dt>Município</dt><dd>São Luís – MA</dd>
     <dt>Site</dt><dd>agilizaconsultoria.com.br</dd>
    </dl>
    <p style="margin-top:var(--s4);font-size:var(--t-xs)">Fonte: comprovante de inscrição no CNPJ, emitido em 06/11/2026.</p>
   </div>
  </aside>
 </div>
</section>''')

# ================= GOVERNANÇA =================
add('governanca','Governança e integridade',
 'Compromissos de integridade, transparência e privacidade da Agiliza Consultoria e Gestão, com acesso à política de privacidade e ao canal de relato.',
 page_head('Governança e integridade','Os compromissos que orientam a atuação da Agiliza com órgãos públicos, empresas e fornecedores.',D,'Institucional') + f'''
<section class="section">
 <div class="wrap split">
  <div class="prose">
   <h2>Compromissos de integridade</h2>
   <ul class="ticks">
    <li>Não oferecer, prometer ou aceitar vantagem indevida, direta ou indiretamente, conforme a Lei nº 12.846/2013</li>
    <li>Respeitar as regras de cada contratação pública, nos termos da Lei nº 14.133/2021</li>
    <li>Identificar e evitar situações de conflito de interesses antes de qualquer atuação</li>
    <li>Não atuar por interposta pessoa nem ocultar quem decide pela empresa</li>
    <li>Não divulgar informação que não possa ser verificada</li>
    <li>Tratar fornecedores e compradores com critérios iguais e registrados</li>
   </ul>
   <h2>Transparência</h2>
   <p>A identificação completa da empresa está disponível em <a href="{link('sobre',D)}#dados-cadastrais">dados cadastrais</a>. As informações usadas no trabalho guardam fonte, data e evidência.</p>
   <h2>Uso de inteligência artificial</h2>
   <p>A Agiliza usa ferramentas de inteligência artificial para apoiar pesquisa e organização. O que é produzido passa por revisão humana, e decisões ficam com pessoas responsáveis.</p>
  </div>
  <aside class="aside">
   <div class="card"><div class="icon">{I['lock']}</div><h3>Política de privacidade</h3><p>Como tratamos dados pessoais, conforme a LGPD.</p><a class="more" href="{link('privacidade',D)}">Ler a política</a></div>
   <div style="height:var(--s4)"></div>
   <div class="card"><div class="icon teal">{I['shield']}</div><h3>Canal de relato</h3><p>Para comunicar condutas contrárias a estes compromissos.</p><a class="more" href="{link('canal-de-relato',D)}">Acessar o canal</a></div>
  </aside>
 </div>
</section>''')

# ================= PRIVACIDADE =================
add('privacidade','Política de privacidade',
 'Política de privacidade da Agiliza Consultoria e Gestão Ltda.: dados tratados, finalidades, direitos do titular conforme a LGPD e ausência de cookies de rastreamento.',
 page_head('Política de privacidade','Como a Agiliza trata dados pessoais, conforme a Lei nº 13.709/2018 (LGPD).',D,'Institucional') + f'''
<section class="section">
 <div class="wrap prose">
  <p><strong>Última atualização:</strong> 18 de dezembro de 2026.</p>
  <h2>1. Quem é o controlador</h2>
  <p>Agiliza Consultoria e Gestão Ltda., CNPJ 44.167.060/0001-79, com sede em São Luís – MA. Canal para assuntos de privacidade: {EMAIL}.</p>
  <h2>2. Que dados tratamos</h2>
  <p>Somente os dados que você decide nos enviar por e-mail, como nome, organização, endereço de e-mail e o conteúdo da mensagem. O site não tem cadastro, área restrita nem formulário que grave dados em servidor.</p>
  <h2>3. Para que usamos</h2>
  <ul><li>Responder ao seu contato ou relato</li><li>Cumprir obrigações legais e regulatórias</li><li>Exercer direitos em processos, quando necessário</li></ul>
  <h2>4. Cookies e medição</h2>
  <p>Este site não usa cookies de rastreamento, pixels de publicidade nem ferramentas de perfilamento. O provedor de hospedagem pode registrar dados técnicos de acesso, como endereço IP e data, por segurança e funcionamento do serviço.</p>
  <h2>5. Compartilhamento</h2>
  <p>Não vendemos nem cedemos dados pessoais para publicidade. Dados podem ser tratados por prestadores de serviço necessários à operação, como o provedor de e-mail e de hospedagem, ou fornecidos a autoridades quando a lei exigir.</p>
  <h2>6. Por quanto tempo guardamos</h2>
  <p>Pelo tempo necessário para atender à finalidade da mensagem e cumprir prazos legais. Depois disso, os dados são eliminados ou anonimizados.</p>
  <h2>7. Seus direitos</h2>
  <p>Você pode pedir confirmação de tratamento, acesso, correção, anonimização, bloqueio, eliminação, portabilidade e informações sobre compartilhamento, além de revogar consentimento, nos termos do art. 18 da LGPD. Escreva para {EMAIL}.</p>
  <h2>8. Segurança</h2>
  <p>Adotamos acesso restrito, contas institucionais próprias e mínimo de dados. Nenhuma senha ou credencial é guardada em arquivos de trabalho.</p>
  <h2>9. Alterações</h2>
  <p>Esta política pode ser atualizada. A data da versão vigente fica no topo desta página.</p>
 </div>
</section>''')

# ================= CANAL DE RELATO =================
add('canal-de-relato','Canal de relato',
 'Canal de relato da Agiliza Consultoria e Gestão para comunicar condutas antiéticas, conflitos de interesse, fraudes ou questões de privacidade, com possibilidade de anonimato.',
 page_head('Canal de relato','Para comunicar condutas contrárias aos compromissos de integridade da Agiliza.',D,'Integridade') + f'''
<section class="section">
 <div class="wrap split">
  <div class="prose">
   <h2>O que pode ser relatado</h2>
   <ul class="ticks"><li>Oferta ou pedido de vantagem indevida</li><li>Conflito de interesses</li><li>Fraude, falsidade ou irregularidade em documentos</li><li>Uso indevido de dados pessoais</li><li>Qualquer conduta contrária aos <a href="{link('governanca',D)}">compromissos de integridade</a></li></ul>
   <h2>Como tratamos o relato</h2>
   <ul class="ticks"><li>Identificação opcional: você pode relatar sem se identificar</li><li>Sigilo sobre a identidade de quem relata</li><li>Proibição de retaliação contra quem relata de boa-fé</li><li>Registro e apuração por pessoa sem envolvimento no caso</li></ul>
  </div>
  <div>{form_contato(D, relato=True)}<p style="margin-top:var(--s3);font-size:var(--t-xs);color:var(--mute)">O formulário apenas prepara a mensagem no seu programa de e-mail. Para anonimato, use um endereço que não o identifique.</p></div>
 </div>
</section>''')

# ================= CONTATO =================
add('contato','Contato',
 'Contato institucional da Agiliza Consultoria e Gestão: e-mail contato@agilizaconsultoria.com.br e dados cadastrais.',
 page_head('Contato','Canal institucional da Agiliza Consultoria e Gestão.',D,'Fale com a Agiliza') + f'''
<section class="section">
 <div class="wrap split">
  <div class="prose">
   <h2>E-mail institucional</h2>
   <p style="font-size:var(--t-xl);font-weight:700;color:var(--blue);word-break:break-word">{EMAIL}</p>
   <div class="note"><p><strong>Em ativação.</strong> O e-mail institucional está sendo configurado. Enquanto isso, o formulário ao lado permanece desativado e nenhuma mensagem é enviada.</p></div>
   <h2>Dados da empresa</h2>
   <dl class="facts"><dt>Razão social</dt><dd>Agiliza Consultoria e Gestão Ltda.</dd><dt>CNPJ</dt><dd>44.167.060/0001-79</dd><dt>Cidade</dt><dd>São Luís – MA</dd></dl>
  </div>
  <div>{form_contato(D)}<p style="margin-top:var(--s3);font-size:var(--t-xs);color:var(--mute)">O formulário apenas prepara a mensagem no seu programa de e-mail; nada é gravado neste site.</p></div>
 </div>
</section>''')

# ================= 404 =================
NOTFOUND = f'''<section class="section notfound"><div class="wrap"><span class="kicker">Erro 404</span><h1>Página não encontrada</h1><p class="lead">O endereço pode ter mudado ou não existir.</p><div class="actions" style="justify-content:center"><a class="btn btn-blue" href="/">Ir para o início</a><a class="btn btn-outline" href="/contato/">Contato</a></div></div></section>'''

def build():
    for slug, title, desc, body, cur, ld in PAGES:
        depth = 0 if slug == '' else 1
        d = os.path.join(OUT, slug) if slug else OUT
        os.makedirs(d, exist_ok=True)
        html = doc(slug, title, desc, body, depth, cur, ld)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
    # 404 (caminhos absolutos: servido em qualquer profundidade)
    h = doc('404', 'Página não encontrada', 'Página não encontrada no site da Agiliza Consultoria e Gestão.', NOTFOUND, 0, 'x')
    h = h.replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">')
    h = h.replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/')
    h = h.replace('<link rel="canonical" href="https://agilizaconsultoria.com.br/404/">\n', '')
    for s, _ in NAV + [('contato',''),('para-compradores',''),('para-fornecedores',''),('privacidade',''),('canal-de-relato','')]:
        h = h.replace(f'href="{s}/', f'href="/{s}/')
    h = h.replace('href="./"', 'href="/"').replace('href="sobre/#', 'href="/sobre/#')
    open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(h)
    # sitemap e robots
    urls = ''.join(f'<url><loc>{DOMAIN}/{(s + "/") if s else ""}</loc><lastmod>{HOJE}</lastmod></url>' for s, *_ in PAGES)
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n')
    if PREVIEW and OUT != ROOT:
        if os.path.exists(os.path.join(OUT, 'assets')): shutil.rmtree(os.path.join(OUT, 'assets'))
        shutil.copytree(os.path.join(ROOT, 'assets'), os.path.join(OUT, 'assets'))
    print('ok', OUT, len(PAGES), 'páginas')

build()
