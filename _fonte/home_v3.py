# Página inicial — layout v3 (redesenho de 18/12/2026).
# Importado por build.py. Usa link(), I, faq() e FAQ_HOME definidos lá.

def hero_panel():
    """Ilustração do método em HTML/CSS (exemplo fictício, marcado como tal)."""
    passos = [
        ('done', 'Entender a demanda', 'fonte · data'),
        ('done', 'Identificar fornecedores', 'fonte · evidência'),
        ('active', 'Comparar condições verificáveis', 'em andamento'),
        ('todo', 'Acompanhar as etapas', 'a seguir'),
    ]
    lis = ''.join(
        f'<li class="hp-{s}"><span class="hp-mark"></span><span class="hp-t">{t}</span><span class="hp-m">{m}</span></li>'
        for s, t, m in passos)
    return f'''<figure class="hero-panel">
 <div class="hp-card" role="img" aria-label="Ilustração do método: uma necessidade de compra passando por quatro etapas, cada uma com fonte, data e evidência registradas.">
  <div class="hp-top"><span class="hp-dots"><i></i><i></i><i></i></span><span class="hp-title">Uma necessidade, do começo ao fim</span></div>
  <div class="hp-demand">
   <span class="hp-label">Necessidade</span>
   <b>Licenças de software para uma equipe</b>
   <div class="hp-meta"><span>quantidade definida</span><span>prazo definido</span><span>local de entrega</span></div>
  </div>
  <ol class="hp-steps">{lis}</ol>
  <div class="hp-trace"><span>Fonte</span><span>Data</span><span>Evidência</span></div>
 </div>
 <figcaption>Exemplo ilustrativo. Não representa um atendimento real.</figcaption>
</figure>'''


def home_body(link, I, faq, FAQ_HOME):
    D = 0
    L = lambda s: link(s, D)
    jornadas = [
        ('comprador', 'Sou comprador', 'Empresas que precisam comprar bem', [
            ('Você descreve a necessidade', 'O que precisa, quanto, até quando e onde. É o ponto de partida de tudo.'),
            ('A Agiliza pesquisa e qualifica', 'Fornecedores compatíveis, com documentação e capacidade de atendimento conferidas.'),
            ('Você decide com clareza', 'Condições comparadas lado a lado, cada uma com origem e validade.'),
        ], 'para-compradores', 'Ver a jornada do comprador'),
        ('fornecedor', 'Sou fornecedor', 'Empresas que querem atender demandas reais', [
            ('A demanda vem primeiro', 'Fornecedores são procurados a partir de uma necessidade concreta, não de um catálogo.'),
            ('Critérios conhecidos', 'Documentação, cobertura, prazos e condições claras, com validade definida.'),
            ('Relação transparente', 'Sem exclusividade presumida e sem vantagens indevidas.'),
        ], 'para-fornecedores', 'Ver a jornada do fornecedor'),
        ('orgao', 'Sou do setor público', 'Gestores e equipes de compras', [
            ('Leitura do que é publicado', 'Planos de contratação, editais e termos de referência como fonte.'),
            ('Foco em entrega digital', 'Soluções que podem ser entregues de forma digital ou remota.'),
            ('Regras de cada contratação', 'Respeito à Lei 14.133/2021 e ao que cada edital determina.'),
        ], 'gov-digital', 'Conhecer a Agiliza Gov Digital'),
    ]
    tabs = ''.join(
        f'<button class="tab" role="tab" id="tab-{k}" aria-controls="painel-{k}" aria-selected="{"true" if n == 0 else "false"}" tabindex="{0 if n == 0 else -1}">{t}</button>'
        for n, (k, t, *_r) in enumerate(jornadas))
    panels = ''
    for n, (k, t, sub, passos, slug, cta) in enumerate(jornadas):
        ps = ''.join(f'<li><span class="j-n">{i+1:02d}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(passos))
        panels += f'<div class="tabpanel" role="tabpanel" id="painel-{k}" aria-labelledby="tab-{k}" tabindex="0"{"" if n == 0 else " hidden"}><p class="j-sub">{sub}</p><ol class="journey">{ps}</ol><a class="btn btn-blue" href="{L(slug)}">{cta}<span aria-hidden="true">→</span></a></div>'

    metodo = [
        ('search', 'Entender a demanda', 'Quem compra, o que precisa, em que quantidade e em que prazo.'),
        ('people', 'Identificar fornecedores', 'Compatíveis com a necessidade, com documentação e capacidade conferidas.'),
        ('compare', 'Comparar condições verificáveis', 'Lado a lado, cada condição com sua origem e sua validade.'),
        ('track', 'Acompanhar as etapas', 'Cada passo registrado: o que foi feito, quando e com base em quê.'),
    ]
    mt = ''.join(f'<li><span class="m-n">{i+1:02d}</span><span class="m-ic">{I[ic]}</span><h3>{t}</h3><p>{d}</p></li>' for i, (ic, t, d) in enumerate(metodo))

    return f'''<section class="hero3">
 <div class="wrap hero3-grid">
  <div class="hero3-copy">
   <span class="eyebrow">Consultoria e gestão em compras</span>
   <h1>Da necessidade<br><span class="accent">à solução.</span></h1>
   <p class="lead">Primeiro entendemos quem compra e o que precisa; depois buscamos quem fornece. Cada etapa com fonte, data e evidência.</p>
   <div class="doors3">
    <a class="door3" href="{L('para-compradores')}"><span class="d-ic">{I['search']}</span><span><b>Sou comprador</b><small>Como tratamos uma necessidade de compra</small></span><span class="d-arrow" aria-hidden="true">→</span></a>
    <a class="door3" href="{L('para-fornecedores')}"><span class="d-ic">{I['people']}</span><span><b>Sou fornecedor</b><small>O papel do fornecedor no método</small></span><span class="d-arrow" aria-hidden="true">→</span></a>
   </div>
   <p class="hero3-gov">Atua em compras públicas? <a href="{L('gov-digital')}">Conheça a Agiliza Gov Digital</a></p>
  </div>
  {hero_panel()}
 </div>
</section>

<section class="ident" aria-label="Identificação da empresa">
 <div class="wrap ident-row">
  <div><span>Razão social</span><b>Agiliza Consultoria e Gestão Ltda.</b></div>
  <div><span>CNPJ</span><b>44.167.060/0001-79</b></div>
  <div><span>Sede</span><b>São Luís – MA</b></div>
  <div><span>Fundação</span><b>2021</b></div>
 </div>
</section>


<section class="section portal-strip">
 <div class="wrap">
  <div class="head3 head3-row"><div><span class="eyebrow">Portal Agiliza</span><h2>Tudo o que você precisa, num só lugar</h2></div><p class="lead">Ferramentas, guias e caminhos para quem compra, quem fornece e quem quer entender as compras públicas.</p></div>
  <div class="portal-tiles">
   <a class="ptile pt-f" href="{L('para-fornecedores')}"><span class="pt-ic">{I['people']}</span><span class="pt-k">Portal do fornecedor</span><b>Prepare-se para atender demandas reais</b><span class="pt-d">Checklist de documentação, como funciona e links oficiais.</span><span class="pt-go" aria-hidden="true">→</span></a>
   <a class="ptile pt-c" href="{L('para-compradores')}"><span class="pt-ic">{I['doc']}</span><span class="pt-k">Portal do comprador</span><b>Monte a sua especificação de compra</b><span class="pt-d">Ferramenta gratuita que roda no seu navegador.</span><span class="pt-go" aria-hidden="true">→</span></a>
   <a class="ptile pt-r" href="{L('radar')}"><span class="pt-ic">{I['search']}</span><span class="pt-k">Radar de oportunidades</span><b>Contratações abertas, ao vivo do PNCP</b><span class="pt-d">Filtre por estado, esfera e palavra-chave.</span><span class="pt-go" aria-hidden="true">→</span></a>
   <a class="ptile pt-k2" href="{L('central')}"><span class="pt-ic">{I['search']}</span><span class="pt-k">Central de conhecimento</span><b>Lei 14.133, glossário e links oficiais</b><span class="pt-d">Guias rápidos com a fonte de cada informação.</span><span class="pt-go" aria-hidden="true">→</span></a>
  </div>
 </div>
</section>
<section class="section">
 <div class="wrap">
  <div class="head3"><span class="eyebrow">Duas frentes</span><h2>Dois públicos, um mesmo método</h2><p class="lead">A Agiliza atua em duas frentes, e somente duas. Cada uma com o seu público e a sua linguagem.</p></div>
  <div class="fronts">
   <a class="front front-gov" href="{L('gov-digital')}">
    <span class="f-ic">{I['gov']}</span>
    <span class="f-aud">Para gestores e equipes de compras públicas</span>
    <h3>Agiliza Gov Digital</h3>
    <p>Contratações públicas federais de soluções entregues de forma digital ou remota, com pesquisa em planos de contratação, editais e termos de referência.</p>
    <ul class="f-chips" aria-label="Exemplos de áreas acompanhadas"><li>Software</li><li>Licenciamento</li><li>Nuvem</li><li>EAD</li><li>Conteúdo digital</li></ul>
    <span class="f-more">Conhecer a frente <span aria-hidden="true">→</span></span>
   </a>
   <a class="front front-sup" href="{L('supply')}">
    <span class="f-ic">{I['supply']}</span>
    <span class="f-aud">Para compradores corporativos e fornecedores</span>
    <h3>Agiliza Supply</h3>
    <p>Fornecimento entre empresas orientado pela demanda: a necessidade do comprador vem antes da busca de fornecedores, com qualificação e comparação de condições verificáveis.</p>
    <ul class="f-chips" aria-label="Princípios da frente"><li>Sob demanda</li><li>Sem estoque especulativo</li><li>Condições verificáveis</li></ul>
    <span class="f-more">Conhecer a frente <span aria-hidden="true">→</span></span>
   </a>
  </div>
 </div>
</section>

<section class="section soft">
 <div class="wrap">
  <div class="head3 head3-row"><div><span class="eyebrow">Como trabalhamos</span><h2>Quatro etapas, nenhuma no escuro</h2></div><p class="lead">O que não pode ser verificado não vira afirmação. Em cada etapa registramos de onde veio a informação, quando foi obtida e o que a comprova.</p></div>
  <ol class="method">{mt}</ol>
  <div class="trace3"><span class="t-label">Em cada etapa:</span><span class="t-chip"><b>Fonte</b> de onde veio</span><span class="t-chip"><b>Data</b> quando foi obtida</span><span class="t-chip"><b>Evidência</b> o que comprova</span><a class="t-link" href="{L('como-trabalhamos')}">Ver o método em detalhe <span aria-hidden="true">→</span></a></div>
 </div>
</section>

<section class="section">
 <div class="wrap">
  <div class="head3"><span class="eyebrow">Para quem é</span><h2>Escolha o seu ponto de partida</h2></div>
  <div class="tabs" data-tabs>
   <div class="tablist" role="tablist" aria-label="Jornadas por público">{tabs}</div>
   {panels}
  </div>
 </div>
</section>

<section class="section soft">
 <div class="wrap">
  <div class="head3"><span class="eyebrow">O que nos guia</span><h2>Método, integridade e tecnologia</h2></div>
  <div class="bento">
   <div class="b-tile b-method"><span class="b-ic">{I['method']}</span><h3>Método</h3><p>Etapas claras, da necessidade à solução, sempre com a origem de cada informação.</p></div>
   <div class="b-tile b-tech"><span class="b-ic">{I['tech']}</span><h3>Tecnologia</h3><p>Pesquisa em dados oficiais e registros organizados, com revisão humana do que é produzido com apoio de inteligência artificial.</p></div>
   <div class="b-tile b-integ dark">
    <span class="b-ic">{I['shield']}</span><h3>Integridade</h3>
    <p>Sem conflito de interesses, sem vantagens indevidas e com respeito às regras de cada contratação. Regras claras fazem parte da proposta, não do rodapé.</p>
    <ul class="b-links">
     <li><a href="{L('governanca')}">Governança e integridade <span aria-hidden="true">→</span></a></li>
     <li><a href="{L('privacidade')}">Política de privacidade <span aria-hidden="true">→</span></a></li>
     <li><a href="{L('canal-de-relato')}">Canal de relato <span aria-hidden="true">→</span></a></li>
    </ul>
   </div>
   <div class="b-tile b-isnot">
    <h3>O que a Agiliza não é</h3>
    <ul class="nots"><li>Portal de licitações ou órgão público</li><li>Loja, catálogo ou marketplace</li><li>Escritório de advocacia ou assessoria jurídica</li><li>Robô de lances</li></ul>
   </div>
  </div>
 </div>
</section>

<section class="section">
 <div class="wrap split">
  <div><span class="eyebrow">Perguntas frequentes</span><h2>O que é bom saber</h2><p class="lead">Respostas curtas sobre o que a Agiliza é, e o que ainda não é.</p></div>
  {faq(FAQ_HOME)}
 </div>
</section>

<section class="cta3">
 <div class="wrap cta3-in">
  <div><h2>Tem uma necessidade de compra?</h2><p>Comece pelo que você precisa. A gente explica como o método se aplica ao seu caso.</p></div>
  <div class="cta3-actions"><a class="btn btn-teal" href="{L('contato')}">Falar com a Agiliza</a><a class="btn btn-ghost" href="{L('como-trabalhamos')}">Entender o método</a></div>
 </div>
</section>'''
