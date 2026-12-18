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
