// In-page export used on instagram.com (run after threads and captions are loaded).
// Reads Instagram's already-loaded Relay store; sends nothing anywhere, saves one JSON file.
(() => {
  const ME = window.__ME;
  const threads = window.__build();
  const slim = (m) => ({
    ts: new Date(m.ts).toISOString(), mine: m.from === ME, type: (m.ct || '').replace('SlideMessage', ''),
    xma: (m.xt || '').replace('SlideMessage', ''), text: m.text || '', title: m.title || '',
    buttons: m.btn || [], links: m.links,
  });
  const self = threads.find((t) => t.title === 'Prashant Jindal');
  const keys = new Set(window.__c.map((x) => x.t.key));
  const others = threads
    .filter((t) => t !== self && (keys.has(t.key) || t.msgs.some((m) => m.from !== ME && m.links.some(window.__ext))))
    .map((t) => {
      const mine = t.msgs.filter((m) => m.from === ME).length;
      return {
        title: t.title, users: t.users, key: t.key, group: !!t.group, mine, loaded: t.msgs.length,
        resourceChat: keys.has(t.key) && mine <= 8,
        // Only what the other side sent that carries a link, file or button.
        messages: t.msgs.filter((m) => m.from !== ME && (m.links.some(window.__ext) || /File/.test(m.ct || '') || m.btn)).map(slim),
      };
    });
  const data = { exported: new Date().toISOString(), threadCount: threads.length,
    self: self.msgs.map(slim), others, meta: window.__meta, metaFailed: window.__mfail };
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([JSON.stringify(data)], { type: 'application/json' }));
  a.download = 'ig_export_insta_learning.json';
  document.body.appendChild(a); a.click(); a.remove();
  return { self: data.self.length, others: others.length, meta: Object.keys(data.meta).length };
})()
