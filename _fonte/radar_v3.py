# Radar de oportunidades: consulta pública ao PNCP feita pelo navegador do visitante.
from portal_v3 import portal_head


def radar_body(link, I, faq, crumbs):
    D = 1
    head = portal_head(
        'Radar de oportunidades',
        'Contratações públicas com recebimento de propostas em aberto, lidas ao vivo do Portal Nacional de Contratações Públicas (PNCP).',
        'Consulta pública ao PNCP', 'Dados oficiais, consultados no momento do acesso',
        [('Consultar agora', '#radar', 'btn-blue'), ('Como ler os dados', '#como-ler', 'btn-line')],
        crumbs('Radar de oportunidades', D))
    ufs = ['MA', 'DF', 'PI', 'PA', 'TO', 'CE', 'BA', 'PE', 'SP', 'RJ', 'MG']
    uf_opts = ''.join(f'<option value="{u}"{" selected" if u == "MA" else ""}>{u}</option>' for u in ufs)
    return head + f'''
<section class="section" id="radar">
 <div class="wrap">
  <form class="radar-form" data-radar-form>
   <div><label for="r-uf">Estado</label><select id="r-uf" name="uf">{uf_opts}</select></div>
   <div><label for="r-esfera">Esfera</label><select id="r-esfera" name="esfera"><option value="F" selected>Federal</option><option value="">Todas</option><option value="E">Estadual</option><option value="M">Municipal</option></select></div>
   <div class="grow"><label for="r-q">Palavra-chave no objeto</label><input id="r-q" name="q" type="search" placeholder="Ex.: software, licença, nuvem, curso"></div>
   <div class="r-btn"><button class="btn btn-blue" type="submit">Consultar</button></div>
  </form>
  <p class="radar-status" data-radar-status aria-live="polite">Escolha os filtros e clique em Consultar. A busca lê até 250 registros do PNCP.</p>
  <div class="radar-list" data-radar-list></div>
  <noscript><p class="small-note">O radar precisa de JavaScript. Você pode consultar diretamente em <a href="https://pncp.gov.br/app/editais">pncp.gov.br</a>.</p></noscript>
 </div>
</section>

<section class="section soft" id="como-ler">
 <div class="wrap">
  <div class="head3"><span class="eyebrow">Como ler os dados</span><h2>O que o radar mostra e o que ele não mostra</h2></div>
  <div class="guides">
   <article class="guide"><h3>De onde vêm</h3><p>Da API pública de consultas do PNCP, endpoint de contratações com período de propostas em aberto. A consulta sai do seu navegador direto para o PNCP.</p><span class="src">Fonte: pncp.gov.br/api/consulta</span></article>
   <article class="guide"><h3>Datas</h3><p>Encerramento é a data informada pelo órgão para o fim do recebimento de propostas. Confirme sempre no edital, que pode ter sido alterado.</p><span class="src">Fonte: edital publicado no PNCP</span></article>
   <article class="guide"><h3>Valores</h3><p>Valor estimado é o informado pelo órgão. Não é preço de referência da Agiliza nem promessa de contratação.</p><span class="src">Fonte: campo valorTotalEstimado do PNCP</span></article>
   <article class="guide"><h3>Limites</h3><p>O radar não substitui a leitura do edital, não indica participação da Agiliza e pode ficar indisponível se o PNCP estiver fora do ar.</p><span class="src">Conteúdo informativo</span></article>
  </div>
  <p class="small-note" style="margin-top:var(--s5)">A Agiliza não é órgão público, não representa o PNCP e não oferece, garante ou intermedeia participação nas contratações listadas.</p>
 </div>
</section>'''
