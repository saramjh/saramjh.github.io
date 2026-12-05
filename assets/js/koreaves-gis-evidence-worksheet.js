(() => {
  'use strict';
  const form = document.querySelector('[data-evidence-worksheet]');
  if (!form) return;
  const empty = form.getAttribute('data-empty-label') || '—';
  const previews = [...form.querySelectorAll('[data-preview-for]')];
  const sync = () => {
    previews.forEach((preview) => {
      const field = document.getElementById(preview.getAttribute('data-preview-for'));
      if (!field || !form.contains(field)) return;
      // Never turn student-entered text into HTML or send it elsewhere.
      preview.textContent = (field.value || '').trim() || empty;
    });
  };
  form.addEventListener('input', sync);
  form.addEventListener('change', sync);
  const print = form.querySelector('[data-action="print"]');
  const printBlank = form.querySelector('[data-action="print-blank"]');
  const clear = form.querySelector('[data-action="clear"]');
  if (print) print.addEventListener('click', () => {
    // A previously cancelled blank-print dialog must not hide completed notes.
    form.removeAttribute('data-print-mode');
    sync();
    if (typeof window.print === 'function') window.print();
  });
  if (printBlank) printBlank.addEventListener('click', () => {
    // The paper-only state never changes field values or their print mirrors.
    form.setAttribute('data-print-mode', 'blank');
    sync();
    if (typeof window.print === 'function') window.print();
  });
  if (clear) clear.addEventListener('click', () => {
    form.reset();
    sync();
  });
  if (typeof window !== 'undefined' && window.addEventListener) {
    window.addEventListener('beforeprint', sync);
    window.addEventListener('afterprint', () => {
      form.removeAttribute('data-print-mode');
    });
  }
  form.setAttribute('data-worksheet-ready', 'true');
  sync();
})();
