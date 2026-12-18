# Portal (v3): áreas do fornecedor e do comprador e Central de conhecimento.
# Conteúdo informativo. Nada aqui coleta ou envia dados: as ferramentas rodam só no navegador.

LINKS_OFICIAIS = [
    ('Compras públicas', [
        ('Compras.gov.br', 'Portal de Compras do Governo Federal', 'https://www.gov.br/compras/pt-br'),
        ('Área do fornecedor', 'Orientações do Compras.gov.br para fornecedores', 'https://www.gov.br/compras/pt-br/fornecedor'),
        ('SICAF Digital', 'Sistema de Cadastramento Unificado de Fornecedores', 'https://www.gov.br/compras/pt-br/sistemas/conheca-o-compras/sicaf-digital'),
        ('PNCP', 'Portal Nacional de Contratações Públicas', 'https://pncp.gov.br/'),
        ('Manuais do Compras.gov.br', 'Manuais oficiais de uso dos sistemas', 'https://www.gov.br/compras/pt-br/acesso-a-informacao/manuais'),
    ]),
    ('Legislação', [
        ('Lei nº 14.133/2021', 'Lei de Licitações e Contratos Administrativos', 'https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm'),
        ('Nova Lei de Licitações', 'Página da nova lei no Compras.gov.br', 'https://www.gov.br/compras/pt-br/nllc'),
        ('Lei nº 13.709/2018 (LGPD)', 'Lei Geral de Proteção de Dados Pessoais', 'https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm'),
    ]),
    ('Integridade e dados', [
        ('CGU', 'Controladoria-Geral da União', 'https://www.gov.br/cgu/pt-br'),
        ('ANPD', 'Autoridade Nacional de Proteção de Dados', 'https://www.gov.br/anpd/pt-br'),
    ]),
]


def linkgrid(groups=None):
    groups = groups or LINKS_OFICIAIS
    out = ''
    for g, items in groups:
        cards = ''.join(
            f'<li><a class="lk" href="{u}" rel="noopener" target="_blank"><b>{t}</b><span>{d}</span><span class="lk-ext" aria-hidden="true">↗</span><span class="sr-only"> (abre em nova aba)</span></a></li>'
            for t, d, u in items)
        out += f'<div class="lk-group" data-filter-item data-text="{g} {" ".join(t + " " + d for t, d, _ in items)}"><h3>{g}</h3><ul class="lk-list">{cards}</ul></div>'
    return f'<div class="lk-groups">{out}</div>'


def portal_head(title, lead, kicker, status, ctas, crumbs_html):
    btns = ''.join(f'<a class="btn {c}" href="{h}">{t}</a>' for t, h, c in ctas)
    return f'''<section class="portal-head">
 <div class="wrap">
  {crumbs_html}
  <span class="eyebrow">{kicker}</span>
  <h1>{title}</h1>
  <p class="lead">{lead}</p>
  <p class="pill-status"><span class="ps-dot" aria-hidden="true"></span>{status}</p>
  <div class="ph-actions">{btns}</div>
 </div>
</section>'''


def fornecedor_body(link, I, faq, crumbs):
    D = 1
    L = lambda s: link(s, D)
    checklist = [
        ('CNPJ ativo, com atividade (CNAE) compatível com o que você fornece', 'Base de tudo'),
        ('Contrato social ou ato constitutivo atualizado', 'Empresa'),
        ('Certidão de regularidade com a Fazenda Federal', 'Regularidade fiscal'),
        ('Certidões de regularidade estadual e municipal', 'Regularidade fiscal'),
        ('Certificado de Regularidade do FGTS (CRF)', 'Regularidade'),
        ('Certidão Negativa de Débitos Trabalhistas (CNDT)', 'Regularidade'),
        ('Cadastro no SICAF, para compras públicas federais', 'Compras públicas'),
        ('Atestados de capacidade técnica de fornecimentos anteriores', 'Qualificação'),
        ('Fichas técnicas, catálogos ou especificações do que você fornece', 'Qualificação'),
        ('Condições comerciais por escrito, com prazo de validade', 'Proposta'),
    ]
    items = ''.join(
        f'<li><label><input type="checkbox" data-check> <span>{t}</span><small>{c}</small></label></li>' for t, c in checklist)
    FAQ = [
        ('Já posso me cadastrar como fornecedor?', 'Ainda não. O cadastro de fornecedores está em preparação e depende de avaliação jurídica e de proteção de dados. Por enquanto, você pode manifestar interesse pela página de contato.'),
        ('A Agiliza cobra para incluir fornecedores?', 'Não há cobrança, inclusão paga nem lista de fornecedores à venda.'),
        ('Preciso ter SICAF?', 'Para fornecer a órgãos públicos federais, o cadastro no SICAF costuma ser exigido. Para fornecimento entre empresas, depende do comprador. Cada contratação define os seus requisitos.'),
        ('A Agiliza garante vendas?', 'Não. A Agiliza não promete volume, prazo nem resultado. O fornecedor é procurado quando há uma demanda real compatível com o que ele oferece.'),
    ]
    head = portal_head(
        'Portal do fornecedor',
        'Atenda demandas reais, com critérios conhecidos e uma relação transparente. Aqui você entende como funciona e já se prepara.',
        'Para fornecedores', 'Cadastro de fornecedores em preparação',
        [('Manifestar interesse', L('contato'), 'btn-blue'), ('Ver o que preparar', '#checklist', 'btn-line')],
        crumbs('Portal do fornecedor', D))
    return head + f'''
<section class="section">
 <div class="wrap">
  <div class="head3"><span class="eyebrow">Por que atender pela Agiliza</span><h2>A demanda vem primeiro. O fornecedor certo vem depois.</h2></div>
  <div class="tiles3">
   <div class="tile"><span class="b-ic">{I['search']}</span><h3>Demanda real</h3><p>Você é procurado a partir de uma necessidade concreta, com especificação, quantidade, prazo e local definidos.</p></div>
   <div class="tile"><span class="b-ic">{I['doc']}</span><h3>Critérios conhecidos</h3><p>Documentação, cobertura, prazos e condições com validade. Você sabe de antemão o que será observado.</p></div>
   <div class="tile"><span class="b-ic">{I['shield']}</span><h3>Relação transparente</h3><p>Sem cobrança para participar, sem exclusividade presumida e sem vantagens indevidas.</p></div>
  </div>
 </div>
</section>

<section class="section soft">
 <div class="wrap">
  <div class="head3"><span class="eyebrow">Como funciona</span><h2>Do contato à proposta, em quatro passos</h2></div>
  <ol class="method">
   <li><span class="m-n">01</span><span class="m-ic">{I['msg']}</span><h3>Manifestação de interesse</h3><p>Você conta o que fornece, onde atende e em que condições.</p></li>
   <li><span class="m-n">02</span><span class="m-ic">{I['search']}</span><h3>Demanda compatível</h3><p>Quando surge uma necessidade aderente, a Agiliza entra em contato.</p></li>
   <li><span class="m-n">03</span><span class="m-ic">{I['doc']}</span><h3>Qualificação</h3><p>Conferência da documentação e da capacidade de atendimento.</p></li>
   <li><span class="m-n">04</span><span class="m-ic">{I['compare']}</span><h3>Condições verificáveis</h3><p>Sua proposta entra na comparação com origem e validade registradas.</p></li>
  </ol>
 </div>
</section>

<section class="section" id="checklist">
 <div class="wrap split">
  <div>
   <span class="eyebrow">Prepare-se</span>
   <h2>Checklist do fornecedor</h2>
   <p class="lead">Marque o que você já tem. A lista fica só no seu navegador: nada é enviado nem guardado.</p>
   <div class="meter" data-meter aria-live="polite"><div class="meter-bar"><span style="width:0%"></span></div><p class="meter-txt"><b data-meter-n>0</b> de {len(checklist)} itens prontos</p></div>
   <p class="small-note">Lista de referência geral. Cada contratação define os seus próprios requisitos.</p>
  </div>
  <ul class="checklist" data-checklist>{items}</ul>
 </div>
</section>

<section class="section soft">
 <div class="wrap">
  <div class="head3"><span class="eyebrow">Links úteis</span><h2>Fontes oficiais para o fornecedor</h2></div>
  {linkgrid([LINKS_OFICIAIS[0]])}
  <p style="margin-top:var(--s5)"><a class="more" href="{L('central')}">Ver todos os guias e links na Central de conhecimento</a></p>
 </div>
</section>

<section class="section">
 <div class="wrap split">
  <div><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas de fornecedores</h2></div>
  {faq(FAQ)}
 </div>
</section>''', FAQ


def comprador_body(link, I, faq, crumbs):
    D = 1
    L = lambda s: link(s, D)
    FAQ = [
        ('Já posso pedir uma cotação pelo portal?', 'Ainda não. O pedido de cotação está em preparação e depende de avaliação jurídica. Você já pode montar a sua especificação aqui e falar com a Agiliza pela página de contato.'),
        ('A especificação que eu monto aqui é enviada?', 'Não. Ela é montada só no seu navegador. Você copia o texto e decide o que fazer com ele.'),
        ('Qual a diferença entre preço público, proposta e simulação?', 'Preço público é o que está publicado por quem vende. Proposta comercial é a condição oferecida por escrito, com validade. Simulação é uma estimativa de trabalho. A Agiliza nunca apresenta uma como se fosse a outra.'),
        ('A Agiliza garante preço ou prazo?', 'Não. A Agiliza não promete preço, prazo nem resultado. O compromisso é com o método: necessidade clara, condições verificáveis e registro de cada etapa.'),
    ]
    head = portal_head(
        'Portal do comprador',
        'Compre a partir da sua necessidade, e não do que já está na prateleira. Monte a sua especificação e veja como o método funciona.',
        'Para compradores', 'Pedido de cotação em preparação',
        [('Montar minha especificação', '#especificacao', 'btn-blue'), ('Falar com a Agiliza', L('contato'), 'btn-line')],
        crumbs('Portal do comprador', D))
    return head + f'''
<section class="section">
 <div class="wrap">
  <div class="head3"><span class="eyebrow">O que você ganha</span><h2>Mais clareza para decidir</h2></div>
  <div class="tiles3">
   <div class="tile"><span class="b-ic">{I['doc']}</span><h3>Especificação primeiro</h3><p>A necessidade bem descrita conduz a busca, e não o contrário.</p></div>
   <div class="tile"><span class="b-ic">{I['compare']}</span><h3>Comparação justa</h3><p>Só entram condições verificáveis, cada uma com origem e validade.</p></div>
   <div class="tile"><span class="b-ic">{I['track']}</span><h3>Tudo registrado</h3><p>Fonte, data e evidência de cada informação, para revisar qualquer decisão depois.</p></div>
  </div>
 </div>
</section>

<section class="section soft" id="especificacao">
 <div class="wrap">
  <div class="head3"><span class="eyebrow">Ferramenta</span><h2>Monte a sua especificação</h2><p class="lead">Preencha o que souber. O texto ao lado se monta sozinho, e você pode copiá-lo. Nada sai do seu navegador.</p></div>
  <div class="spec" data-spec>
   <form class="spec-form" data-spec-form>
    <div><label for="s-oque">O que você precisa comprar</label><input id="s-oque" data-k="O que" placeholder="Ex.: licenças de software de escritório"></div>
    <div class="two"><div><label for="s-qtd">Quantidade</label><input id="s-qtd" data-k="Quantidade" placeholder="Ex.: 40 unidades"></div><div><label for="s-prazo">Prazo desejado</label><input id="s-prazo" data-k="Prazo" placeholder="Ex.: até 30 dias"></div></div>
    <div><label for="s-local">Local de entrega ou de prestação</label><input id="s-local" data-k="Local" placeholder="Ex.: São Luís – MA, ou remoto"></div>
    <div><label for="s-req">Requisitos técnicos indispensáveis</label><textarea id="s-req" data-k="Requisitos" placeholder="Um por linha"></textarea></div>
    <div><label for="s-crit">Como você vai comparar</label><select id="s-crit" data-k="Critério"><option value="">Escolha</option><option>Menor preço, atendidos os requisitos</option><option>Melhor relação entre preço e qualidade</option><option>Menor prazo de entrega</option><option>Outro critério</option></select></div>
    <div><label for="s-obs">Observações</label><textarea id="s-obs" data-k="Observações" placeholder="Garantia, suporte, forma de pagamento desejada..."></textarea></div>
   </form>
   <div class="spec-out">
    <div class="spec-paper"><span class="hp-label">Especificação</span><pre data-spec-out>Comece preenchendo o que você precisa.</pre></div>
    <button class="btn btn-blue" type="button" data-copy>Copiar especificação</button>
    <p class="small-note" data-copy-status role="status"></p>
   </div>
  </div>
 </div>
</section>

<section class="section">
 <div class="wrap">
  <div class="head3"><span class="eyebrow">Transparência</span><h2>Três coisas que nunca se confundem</h2></div>
  <div class="tiles3">
   <div class="tile"><h3>Preço público</h3><p>O que está publicado por quem vende, com a data em que foi consultado.</p></div>
   <div class="tile"><h3>Proposta comercial</h3><p>A condição oferecida por escrito, com prazo de validade e identificação de quem oferece.</p></div>
   <div class="tile"><h3>Simulação</h3><p>Uma estimativa de trabalho, sempre identificada como tal. Nunca é apresentada como oferta.</p></div>
  </div>
 </div>
</section>

<section class="section soft">
 <div class="wrap split">
  <div><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas de compradores</h2></div>
  {faq(FAQ)}
 </div>
</section>''', FAQ


def central_body(link, I, faq, crumbs):
    D = 1
    L = lambda s: link(s, D)
    guias = [
        ('Modalidades de licitação', 'Pregão, concorrência, concurso, leilão e diálogo competitivo.', 'Lei 14.133/2021, art. 28'),
        ('Critérios de julgamento', 'Menor preço, maior desconto, melhor técnica ou conteúdo artístico, técnica e preço, maior lance e maior retorno econômico.', 'Lei 14.133/2021, art. 33'),
        ('Fases da licitação', 'Preparatória, divulgação do edital, propostas e lances, julgamento, habilitação, recursos e homologação.', 'Lei 14.133/2021, art. 17'),
        ('Prazos para propostas', 'Os prazos mínimos entre a divulgação do edital e as propostas variam conforme o objeto e o critério de julgamento, de 8 a 60 dias úteis.', 'Lei 14.133/2021, art. 55'),
        ('Habilitação', 'Documentos jurídicos, técnicos, fiscais, sociais, trabalhistas e econômico-financeiros exigidos do licitante.', 'Lei 14.133/2021, arts. 62 a 70'),
        ('Contratação direta', 'Hipóteses de inexigibilidade e de dispensa de licitação, cada uma com seus requisitos.', 'Lei 14.133/2021, arts. 74 e 75'),
        ('Plano de contratações anual', 'Os órgãos podem elaborar o plano de contratações anual para planejar as compras do ano seguinte.', 'Lei 14.133/2021, art. 12, VII'),
        ('Portal Nacional (PNCP)', 'Sítio oficial de divulgação dos atos exigidos pela lei, como editais, contratos e atas.', 'Lei 14.133/2021, art. 174'),
    ]
    gcards = ''.join(f'<article class="guide" data-filter-item data-text="{t} {d} {s}"><h3>{t}</h3><p>{d}</p><span class="src">Fonte: {s}</span></article>' for t, d, s in guias)
    gloss = [
        ('ARP', 'Ata de registro de preços: documento que registra preços e condições para contratações futuras.'),
        ('CNDT', 'Certidão Negativa de Débitos Trabalhistas.'),
        ('CRF', 'Certificado de Regularidade do FGTS.'),
        ('ETP', 'Estudo técnico preliminar: documento que caracteriza o interesse público e a melhor solução para a necessidade.'),
        ('Homologação', 'Ato da autoridade que confirma o resultado do processo de contratação.'),
        ('Adjudicação', 'Atribuição do objeto da licitação ao licitante vencedor.'),
        ('PCA', 'Plano de contratações anual do órgão.'),
        ('PNCP', 'Portal Nacional de Contratações Públicas.'),
        ('SICAF', 'Sistema de Cadastramento Unificado de Fornecedores do governo federal.'),
        ('TR', 'Termo de referência: documento que define o objeto e as condições de uma contratação de bens e serviços.'),
    ]
    gl = ''.join(f'<div class="g-item" data-filter-item data-text="{t} {d}"><dt>{t}</dt><dd>{d}</dd></div>' for t, d in gloss)
    head = portal_head(
        'Central de conhecimento',
        'Guias rápidos, glossário e links oficiais sobre compras públicas e corporativas, num lugar só.',
        'Para todos os públicos', 'Atualizado em 18/12/2026',
        [('Ir para os guias', '#guias', 'btn-blue'), ('Links oficiais', '#links', 'btn-line')],
        crumbs('Central de conhecimento', D))
    return head + f'''
<section class="section" id="guias">
 <div class="wrap">
  <div class="finder"><label for="busca" class="sr-only">Buscar na Central</label><span class="f-ic2" aria-hidden="true">{I['search']}</span><input id="busca" type="search" placeholder="Buscar: pregão, SICAF, habilitação, prazos..." data-filter><span class="finder-n" data-filter-n aria-live="polite"></span></div>
  <div class="head3" style="margin-top:var(--s7)"><span class="eyebrow">Guias rápidos</span><h2>Lei 14.133 em pontos essenciais</h2><p class="lead">Resumos informativos com a fonte de cada um. Não substituem a leitura da lei nem orientação profissional.</p></div>
  <div class="guides">{gcards}</div>
 </div>
</section>

<section class="section soft">
 <div class="wrap">
  <div class="head3"><span class="eyebrow">Glossário</span><h2>Siglas e termos do dia a dia</h2></div>
  <dl class="glossary">{gl}</dl>
 </div>
</section>

<section class="section" id="links">
 <div class="wrap">
  <div class="head3"><span class="eyebrow">Diretório</span><h2>Links oficiais</h2><p class="lead">Só fontes oficiais. Os links abrem em nova aba.</p></div>
  {linkgrid()}
  <p class="small-note" style="margin-top:var(--s5)">Conteúdo informativo, sem caráter de orientação jurídica. A Agiliza não é órgão público nem escritório de advocacia.</p>
 </div>
</section>'''
