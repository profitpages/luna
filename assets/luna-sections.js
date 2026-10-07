/* Luna sections: set builder, fit finder, bundle builder.
   Uses window.LunaCart (theme.js) to add to the bag and open the drawer. */
(() => {
  const define = (n, c) => { if (!customElements.get(n)) customElements.define(n, c); };
  const money = (c) => (window.LunaFormatMoney ? window.LunaFormatMoney(c) : (c / 100).toFixed(2));
  const addToBag = async (items, btn, errEl) => {
    if (!items.length || !window.LunaCart) return;
    if (errEl) errEl.hidden = true;
    btn.classList.add('is-loading');
    try { await window.LunaCart.addItems(items); window.LunaCart.afterAdd(); btn.classList.add('is-added'); setTimeout(() => btn.classList.remove('is-added'), 1800); }
    catch (e) { if (errEl) { errEl.textContent = e.message; errEl.hidden = false; } }
    finally { btn.classList.remove('is-loading'); }
  };

  /* ---------- Set builder: one top + one bottom, sized separately ---------- */
  class SetBuilder extends HTMLElement {
    connectedCallback() {
      this.btn = this.querySelector('[data-setb-add]');
      this.err = this.querySelector('[data-setb-error]');
      this.addEventListener('change', (e) => {
        if (e.target.matches('.setb__radio')) this.pick(e.target);
        if (e.target.matches('[data-setb-variant]')) this.update();
      });
      this.btn?.addEventListener('click', () => addToBag(this.items(), this.btn, this.err));
      this.update();
    }
    pick(radio) {
      const row = radio.closest('[data-setb-row]');
      row.querySelectorAll('[data-setb-variant]').forEach((s) => { s.hidden = s.dataset.setbVariant !== radio.value; });
      this.update();
    }
    chosen(key) {
      const row = this.querySelector(`[data-setb-row="${key}"]`);
      const radio = row?.querySelector('.setb__radio:checked');
      if (!radio) return null;
      const sel = row.querySelector(`[data-setb-variant="${radio.value}"]`);
      const opt = sel?.selectedOptions[0];
      if (!opt || opt.disabled) return { title: radio.dataset.title, id: null, price: 0, size: '' };
      return { title: radio.dataset.title, id: Number(opt.value), price: Number(opt.dataset.price || 0), size: sel.options.length > 1 ? opt.textContent.trim() : '' };
    }
    items() { return ['top', 'bottom'].map((k) => this.chosen(k)).filter((c) => c && c.id).map((c) => ({ id: c.id, quantity: 1 })); }
    update() {
      let total = 0;
      let ready = 0;
      ['top', 'bottom'].forEach((k) => {
        const c = this.chosen(k);
        const li = this.querySelector(`[data-setb-pick="${k}"]`);
        if (!li) return;
        li.querySelector('[data-setb-name]').textContent = c ? c.title : this.dataset.empty;
        li.querySelector('[data-setb-size]').textContent = c && c.size ? c.size : '';
        li.classList.toggle('is-set', !!(c && c.id));
        if (c && c.id) { total += c.price; ready += 1; }
      });
      this.querySelector('[data-setb-total]').textContent = money(total);
      if (this.btn) this.btn.disabled = ready === 0;
    }
  }
  define('set-builder', SetBuilder);

  /* ---------- Fit finder: show the first result matching every answered question ---------- */
  class FitFinder extends HTMLElement {
    connectedCallback() {
      this.qs = [...this.querySelectorAll('[data-ffind-q]')];
      this.matches = [...this.querySelectorAll('[data-ffind-match]')];
      this.prompt = this.querySelector('[data-ffind-prompt]');
      this.addEventListener('change', () => this.show());
      document.addEventListener('shopify:block:select', (e) => {
        if (!this.contains(e.target) || !e.target.matches('[data-ffind-match]')) return;
        this.matches.forEach((m) => { m.hidden = m !== e.target; });
        if (this.prompt) this.prompt.hidden = true;
      });
    }
    show() {
      const ans = {};
      this.qs.forEach((q) => { ans[q.dataset.ffindQ] = q.querySelector('input:checked')?.value; });
      const done = this.qs.every((q) => ans[q.dataset.ffindQ]);
      const norm = (v) => (v || '').trim().toLowerCase();
      const fits = (m) => [1, 2, 3].every((i) => !m.dataset[`a${i}`] || norm(m.dataset[`a${i}`]) === norm(ans[i]));
      const hit = done ? this.matches.find(fits) : null;
      this.matches.forEach((m) => { m.hidden = m !== hit; });
      if (this.prompt) this.prompt.hidden = !!hit;
    }
  }
  define('fit-finder', FitFinder);

  /* ---------- Bundle builder: tick pieces, see the total, add them together ---------- */
  class BundleBuilder extends HTMLElement {
    connectedCallback() {
      this.btn = this.querySelector('[data-bundle-add]');
      this.err = this.querySelector('[data-bundle-error]');
      this.min = Number(this.dataset.min || 2);
      this.pct = Number(this.dataset.pct || 0);
      this.addEventListener('change', () => this.update());
      this.btn?.addEventListener('click', () => addToBag(this.picked().map((p) => ({ id: p.id, quantity: 1 })), this.btn, this.err));
      this.update();
    }
    picked() {
      return [...this.querySelectorAll('.bundle__item')].map((li) => {
        const box = li.querySelector('[data-bundle-check]');
        const v = li.querySelector('[data-bundle-variant]');
        const opt = v?.tagName === 'SELECT' ? v.selectedOptions[0] : v;
        return { li, box, title: box?.dataset.title, id: Number(opt?.value), price: Number(opt?.dataset.price || 0), ok: box?.checked && !box.disabled && opt && !opt.disabled };
      }).filter((p) => p.ok);
    }
    update() {
      this.querySelectorAll('.bundle__item').forEach((li) => {
        const v = li.querySelector('[data-bundle-variant]');
        const opt = v?.tagName === 'SELECT' ? v.selectedOptions[0] : v;
        const pr = li.querySelector('[data-bundle-price]');
        if (pr && opt) pr.textContent = money(Number(opt.dataset.price || 0));
        li.classList.toggle('is-on', !!li.querySelector('[data-bundle-check]')?.checked);
      });
      const picks = this.picked();
      const sum = picks.reduce((n, p) => n + p.price, 0);
      const ready = picks.length >= this.min;
      const total = ready && this.pct > 0 ? Math.round(sum * (100 - this.pct) / 100) : sum;
      const names = this.querySelector('[data-bundle-names]');
      names.textContent = picks.length ? picks.map((p) => p.title).join(' + ') : names.dataset.empty;
      this.querySelector('[data-bundle-total]').textContent = money(total);
      const was = this.querySelector('[data-bundle-was]');
      was.hidden = total === sum;
      was.textContent = total === sum ? '' : money(sum);
      const note = this.querySelector('[data-bundle-note]');
      if (!note.dataset.base) note.dataset.base = note.textContent;
      note.textContent = ready ? note.dataset.ready : note.dataset.base;
      if (this.btn) this.btn.disabled = picks.length === 0;
    }
  }
  define('bundle-builder', BundleBuilder);
})();
