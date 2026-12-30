{
  const menu = document.querySelector('.menu'), nav = document.querySelector('nav');
  menu.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    menu.setAttribute('aria-expanded', open);
    menu.textContent = open ? 'Close' : 'Menu';
  });
  const caret = document.querySelector('.caret'), has = caret.parentElement;
  const show = on => { has.classList.toggle('open', on); caret.setAttribute('aria-expanded', on); };
  caret.addEventListener('click', () => show(!has.classList.contains('open')));
  document.addEventListener('keydown', ev => { if (ev.key === 'Escape') show(false); });
  document.addEventListener('click', ev => { if (!has.contains(ev.target)) show(false); });

  // Enquiry and feedback forms: open WhatsApp or the visitor's email app with the message filled in.
  const form = document.querySelector('form');
  if (form) {
    const fields = [...form.querySelectorAll('input,select,textarea')], $ = i => document.getElementById(i), go = $('go');
    const wa = go.href.split('?')[0], mail = document.querySelector('footer a[href^="mailto:"]').getAttribute('href');
    try { const d = JSON.parse(sessionStorage.getItem(form.id) || '{}'); fields.forEach(f => { if (d[f.id]) f.value = d[f.id]; }); } catch (e) {}
    form.addEventListener('input', () => {
      try { sessionStorage.setItem(form.id, JSON.stringify(Object.fromEntries(fields.map(f => [f.id, f.value])))); } catch (e) {}
    });
    const fb = () => { $('topic').value = 'Feedback'; };
    if ($('topic') && location.hash === '#feedback') fb();
    document.querySelectorAll('[data-feedback]').forEach(a => a.addEventListener('click', fb));
    form.addEventListener('submit', ev => {
      ev.preventDefault();
      const text = form.dataset.title + ' from the website\n' + fields.filter(f => f.value.trim()).map(f => f.labels[0].textContent.replace(' (optional)', '') + ': ' + f.value.trim()).join('\n');
      const byMail = ev.submitter && ev.submitter.value === 'mail';
      go.href = byMail ? mail + '?subject=' + encodeURIComponent(form.dataset.title + ' from the website') + '&body=' + encodeURIComponent(text) : wa + '?text=' + encodeURIComponent(text);
      $('text').textContent = text;
      $('out').hidden = false;
      $('out').focus();
      go.click();
    });
    $('copy').addEventListener('click', async () => {
      try { await navigator.clipboard.writeText($('text').textContent); $('copy').textContent = 'Copied'; }
      catch (e) { $('copy').textContent = 'Select the text above to copy it'; }
    });
  }
}
