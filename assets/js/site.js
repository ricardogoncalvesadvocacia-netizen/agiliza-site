/* Agiliza — JavaScript mínimo: menu móvel e formulários por e-mail (mailto).
   Sem cookies, sem rastreamento, sem servidor. */
(function () {
  'use strict';

  /* Mude para true SOMENTE depois do teste autorizado de envio e recebimento
     com contas da Agiliza (ver CHECKLIST_PRE_PUBLICACAO.md). */
  var CANAL_ATIVO = false;
  var EMAIL = 'contato@agilizaconsultoria.com.br';

  /* Menu móvel */
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('menu');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
      btn.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        nav.classList.remove('open');
        btn.setAttribute('aria-expanded', 'false');
        btn.setAttribute('aria-label', 'Abrir menu');
        btn.focus();
      }
    });
  }


  /* Sombra no cabeçalho ao rolar */
  var head = document.querySelector('.site-header');
  if (head) {
    var onScroll = function () { head.classList.toggle('scrolled', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* Abas acessíveis (jornadas por público) */
  document.querySelectorAll('[data-tabs]').forEach(function (box) {
    var tabs = Array.prototype.slice.call(box.querySelectorAll('[role=tab]'));
    function select(t, focus) {
      tabs.forEach(function (x) {
        var on = x === t;
        x.setAttribute('aria-selected', String(on));
        x.tabIndex = on ? 0 : -1;
        document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) t.focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t, false); });
      t.addEventListener('keydown', function (e) {
        var n = null;
        if (e.key === 'ArrowRight') n = tabs[(i + 1) % tabs.length];
        if (e.key === 'ArrowLeft') n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (e.key === 'Home') n = tabs[0];
        if (e.key === 'End') n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n, true); }
      });
    });
  });


  /* Checklist do fornecedor: medidor de progresso (nada é guardado) */
  document.querySelectorAll('[data-checklist]').forEach(function (list) {
    var boxes = list.querySelectorAll('[data-check]');
    var meter = document.querySelector('[data-meter]');
    function upd() {
      var n = 0; boxes.forEach(function (b) { if (b.checked) n++; });
      if (meter) {
        meter.querySelector('.meter-bar span').style.width = Math.round(n / boxes.length * 100) + '%';
        meter.querySelector('[data-meter-n]').textContent = n;
      }
    }
    boxes.forEach(function (b) { b.addEventListener('change', upd); });
    upd();
  });

  /* Montador de especificação: texto gerado só no navegador */
  document.querySelectorAll('[data-spec]').forEach(function (box) {
    var form = box.querySelector('[data-spec-form]');
    var out = box.querySelector('[data-spec-out]');
    var copy = box.querySelector('[data-copy]');
    var st = box.querySelector('[data-copy-status]');
    var vazio = out.textContent;
    function render() {
      var lines = [];
      form.querySelectorAll('[data-k]').forEach(function (el) {
        var v = el.value.trim();
        if (!v) return;
        var k = el.getAttribute('data-k');
        if (el.tagName === 'TEXTAREA' && v.indexOf('\n') > -1) {
          lines.push(k + ':'); v.split('\n').forEach(function (l) { if (l.trim()) lines.push('  - ' + l.trim()); });
        } else { lines.push(k + ': ' + v); }
      });
      out.textContent = lines.length ? 'ESPECIFICAÇÃO DE COMPRA\n\n' + lines.join('\n') : vazio;
    }
    form.addEventListener('input', render);
    form.addEventListener('submit', function (e) { e.preventDefault(); });
    copy.addEventListener('click', function () {
      var txt = out.textContent;
      if (txt === vazio) { st.textContent = 'Preencha pelo menos um campo antes de copiar.'; return; }
      if (navigator.clipboard) {
        navigator.clipboard.writeText(txt).then(function () { st.textContent = 'Especificação copiada.'; }, function () { st.textContent = 'Não foi possível copiar. Selecione o texto e copie manualmente.'; });
      } else { st.textContent = 'Selecione o texto e copie manualmente.'; }
    });
  });

  /* Busca da Central de conhecimento */
  var filtro = document.querySelector('[data-filter]');
  if (filtro) {
    var itens = document.querySelectorAll('[data-filter-item]');
    var cont = document.querySelector('[data-filter-n]');
    var norm = function (t) { return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
    filtro.addEventListener('input', function () {
      var q = norm(filtro.value.trim()), n = 0;
      itens.forEach(function (it) {
        var ok = !q || norm(it.getAttribute('data-text')).indexOf(q) > -1;
        it.hidden = !ok; if (ok) n++;
      });
      cont.textContent = q ? n + (n === 1 ? ' resultado' : ' resultados') : '';
    });
  }

  /* Radar de oportunidades: consulta pública à API do PNCP */
  var rForm = document.querySelector('[data-radar-form]');
  if (rForm) {
    var rStatus = document.querySelector('[data-radar-status]');
    var rList = document.querySelector('[data-radar-list]');
    var API = 'https://pncp.gov.br/api/consulta/v1/contratacoes/proposta';
    var norm = function (t) { return (t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); };
    var fmtD = function (iso) { if (!iso) return 'não informado'; var d = new Date(iso); return isNaN(d) ? iso : d.toLocaleString('pt-BR', { dateStyle: 'short', timeStyle: 'short' }); };
    var fmtV = function (v) { return (typeof v === 'number' && v > 0) ? v.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' }) : 'não informado'; };
    var el = function (tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
    var today = function () { var d = new Date(); d.setFullYear(d.getFullYear() + 1); return d.toISOString().slice(0, 10).replace(/-/g, ''); };
    var wait = function (ms) { return new Promise(function (r) { setTimeout(r, ms); }); };
    var getPage = function (uf, p, tries) {
      return fetch(API + '?dataFinal=' + today() + '&uf=' + encodeURIComponent(uf) + '&pagina=' + p + '&tamanhoPagina=50', { headers: { Accept: 'application/json' } })
        .then(function (r) {
          if (r.status === 429 && (tries || 0) < 2) return wait(4000).then(function () { return getPage(uf, p, (tries || 0) + 1); });
          if (r.status === 204) return { data: [], totalPaginas: 0, totalRegistros: 0 };
          if (!r.ok) throw new Error('HTTP ' + r.status);
          return r.json();
        });
    };
    var card = function (c) {
      var o = c.orgaoEntidade || {}, u = c.unidadeOrgao || {};
      var a = el('article', 'r-item');
      a.appendChild(el('span', 'r-org', (o.razaoSocial || 'Órgão não informado') + (u.nomeUnidade ? ' · ' + u.nomeUnidade : '')));
      a.appendChild(el('h3', null, c.objetoCompra || 'Objeto não informado'));
      var m = el('div', 'r-meta');
      [['Modalidade', c.modalidadeNome], ['Município', (u.municipioNome || '') + (u.ufSigla ? '/' + u.ufSigla : '')], ['Encerramento das propostas', fmtD(c.dataEncerramentoProposta)], ['Valor estimado pelo órgão', fmtV(c.valorTotalEstimado)]].forEach(function (kv) {
        var s = el('span'); s.appendChild(el('b', null, kv[0] + ': ')); s.appendChild(document.createTextNode(kv[1] || 'não informado')); m.appendChild(s);
      });
      a.appendChild(m);
      var foot = el('div', 'r-meta');
      foot.appendChild(el('span', 'r-tag', 'PNCP ' + (c.numeroControlePNCP || '')));
      var l = null;
      if (o.cnpj && c.anoCompra && c.sequencialCompra) {
        l = el('a', null, 'Abrir no PNCP');
        l.href = 'https://pncp.gov.br/app/editais/' + o.cnpj + '/' + c.anoCompra + '/' + c.sequencialCompra;
        l.target = '_blank'; l.rel = 'noopener';
        foot.appendChild(l);
      }
      var cp = el('button', 'r-copy', 'Copiar para a Central');
      cp.type = 'button';
      cp.addEventListener('click', function () {
        var txt = ['PNCP: ' + (c.numeroControlePNCP || ''), 'Órgão: ' + (o.razaoSocial || '') + (u.nomeUnidade ? ' / ' + u.nomeUnidade : '') + (o.cnpj ? ' (CNPJ ' + o.cnpj + ')' : ''), 'Objeto: ' + (c.objetoCompra || '').replace(/\s+/g, ' '), 'Modalidade: ' + (c.modalidadeNome || ''), 'Encerramento: ' + fmtD(c.dataEncerramentoProposta), 'Valor estimado: ' + fmtV(c.valorTotalEstimado), 'Link: ' + (l ? l.href : '')].join('\n');
        var done = function () { cp.textContent = 'Copiado'; setTimeout(function () { cp.textContent = 'Copiar para a Central'; }, 2000); };
        if (navigator.clipboard) navigator.clipboard.writeText(txt).then(done, function () { cp.textContent = 'Não foi possível copiar'; });
      });
      foot.appendChild(cp);
      a.appendChild(foot);
      return a;
    };
    rForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var uf = rForm.uf.value, esf = rForm.esfera.value, q = norm(rForm.q.value.trim());
      var btn = rForm.querySelector('[type=submit]');
      btn.disabled = true; rList.textContent = '';
      rStatus.textContent = 'Consultando o PNCP...';
      var all = [];
      var run = function (p, total) {
        if (p > Math.min(total, 5)) return Promise.resolve();
        return getPage(uf, p).then(function (j) {
          all = all.concat(j.data || []);
          rStatus.textContent = 'Consultando o PNCP... ' + all.length + ' de ' + (j.totalRegistros || all.length) + ' registros lidos.';
          return wait(1100).then(function () { return run(p + 1, j.totalPaginas || 0); });
        });
      };
      getPage(uf, 1).then(function (j) {
        all = j.data || [];
        return wait(1100).then(function () { return run(2, j.totalPaginas || 0); }).then(function () { return j.totalRegistros || all.length; });
      }).then(function (total) {
        var hits = all.filter(function (c) {
          var o = c.orgaoEntidade || {};
          if (esf && o.esferaId !== esf) return false;
          if (q && norm(c.objetoCompra).indexOf(q) < 0) return false;
          return true;
        }).sort(function (a, b) { return (a.dataEncerramentoProposta || '').localeCompare(b.dataEncerramentoProposta || ''); });
        hits.forEach(function (c) { rList.appendChild(card(c)); });
        var base = all.length < total ? ' (lidos ' + all.length + ' de ' + total + ' registros do estado)' : ' (de ' + total + ' registros do estado)';
        rStatus.textContent = hits.length + (hits.length === 1 ? ' contratação encontrada' : ' contratações encontradas') + base + '. Consulta feita em ' + new Date().toLocaleString('pt-BR') + '.';
      }).catch(function () {
        rStatus.textContent = 'Não foi possível consultar o PNCP agora. Tente de novo em alguns minutos ou acesse pncp.gov.br diretamente.';
      }).then(function () { btn.disabled = false; });
    });
  }

  /* Formulários institucionais (contato e relato) */
  document.querySelectorAll('form[data-mailto]').forEach(function (form) {
    var status = form.querySelector('.status');
    var submit = form.querySelector('[type=submit]');
    if (!CANAL_ATIVO) {
      submit.setAttribute('aria-disabled', 'true');
      status.className = 'status wait';
      status.hidden = false;
      status.textContent = 'O e-mail institucional ' + EMAIL + ' está em ativação. Por enquanto, este formulário não envia mensagens.';
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!CANAL_ATIVO) { status.focus(); return; }
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var lines = [];
      form.querySelectorAll('[data-label]').forEach(function (el) {
        var v = el.type === 'radio' ? (el.checked ? el.value : null) : el.value.trim();
        if (v) lines.push(el.getAttribute('data-label') + ': ' + v);
      });
      var subject = form.getAttribute('data-subject') || 'Contato pelo site';
      status.className = 'status ok';
      status.hidden = false;
      status.textContent = 'Abrimos o seu programa de e-mail com a mensagem pronta. Ela só será enviada quando você clicar em Enviar nesse programa. Se nada abrir, escreva para ' + EMAIL + '.';
      window.location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
    });
  });
})();
