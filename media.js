(function () {
  var manifest = null;
  function idsOf(slot) {
    var el = slot.querySelector('.slot-body');
    if (!el) return [];
    var m = el.textContent.match(/\b[MS]\dN?-\d\d[a-z]?(?:\/\d\d)?\b/g) || [];
    var ids = [];
    m.forEach(function (raw) {
      var parts = raw.split('/');
      var prefix = parts[0].split('-')[0] + '-';
      ids.push(parts[0]);
      for (var i = 1; i < parts.length; i++) ids.push(prefix + parts[i]);
    });
    return ids.filter(function (v, i) { return ids.indexOf(v) === i; });
  }
  function probe(url) {
    return fetch(url, { method: 'HEAD' }).then(function (r) { return r.ok; }).catch(function () { return false; });
  }
  function loadManifest() {
    if (manifest !== null) return Promise.resolve(manifest);
    return fetch('media.json').then(function (r) { return r.ok ? r.json() : {}; }).catch(function () { return {}; })
      .then(function (j) { manifest = j || {}; return manifest; });
  }
  function isVideo(src) { return /\.(mp4|webm|mov|m4v)(\?|#|$)/i.test(src); }
  function embedSrc(src) {
    var m = src.match(/(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/shorts\/)([\w-]+)/i);
    if (m) return 'https://www.youtube.com/embed/' + m[1];   // youtube links convert to embed URLs
    return null;
  }
  function applyOne(slot, src) {
    var streamIframe = /https:\/\/[a-z0-9-]+\.cloudflarestream\.com\/[\w-]+\/iframe/i.test(src);
    var iframeUrl = (/youtube\.com|youtu\.be/i.test(src)) ? embedSrc(src) : (streamIframe ? src : null);
    if (iframeUrl) {
      var f = document.createElement('iframe');
      f.src = iframeUrl; f.style.width = '100%'; f.style.aspectRatio = '16 / 9'; f.style.border = '0';
      f.allow = 'fullscreen; picture-in-picture';
      var fi = document.createElement('div'); fi.className = 'phone'; fi.appendChild(f);
      slot.appendChild(fi);
      return;
    }
    if (isVideo(src)) {
      var v = document.createElement('video');
      v.controls = true; v.preload = 'metadata'; v.style.width = '100%'; v.src = src;
      var pv = document.createElement('div'); pv.className = 'phone'; pv.appendChild(v);
      slot.appendChild(pv);
    } else {
      var im = document.createElement('img');
      im.src = src; im.style.width = '100%';
      var pi = document.createElement('div'); pi.className = 'phone'; pi.appendChild(im);
      slot.appendChild(pi);
    }
  }
  function knownMedia(src) {
    if (!src) return false;
    if (/youtube\.com|youtu\.be/i.test(src)) return true;
    if (/https:\/\/[a-z0-9-]+\.cloudflarestream\.com\/[\w-]+\/iframe/i.test(src)) return true;
    return /\.(mp4|webm|mov|m4v|jpe?g|png|gif|svg)(\?|#|$)/i.test(src);
  }
  function manifestSrc(ids) {
    var out = [];
    for (var i = 0; i < ids.length; i++) {
      var e = manifest[ids[i]];
      if (!e) continue;
      var src = typeof e === 'string' ? e : (e.src || null);
      if (src && knownMedia(src)) out.push(src);
    }
    return out;
  }
  function upgrade(slot) {
    var ids = idsOf(slot);
    if (!ids.length) return Promise.resolve();
    return loadManifest().then(function (mf) {
      var ext = manifestSrc(ids);
      if (ext.length) {
        slot.innerHTML = '';
        ext.forEach(function (src) { applyOne(slot, src); });
        return;
      }
      var vidProbes = [];
      ids.forEach(function (id) { vidProbes.push(probe('vid/' + id + '.mp4').then(function (ok) { return ok ? 'vid/' + id + '.mp4' : null; })); });
      var imgProbes = [];
      ids.forEach(function (id) {
        imgProbes.push(probe('img/' + id + '.jpg').then(function (ok) {
          return ok ? 'img/' + id + '.jpg' : probe('img/' + id + '.png').then(function (ok2) { return ok2 ? 'img/' + id + '.png' : null; });
        }));
      });
      return Promise.all(vidProbes).then(function (vids) {
        return Promise.all(imgProbes).then(function (imgs) {
          var found = vids.filter(Boolean).concat(imgs.filter(Boolean));
          if (!found.length) return;
          slot.innerHTML = '';
          found.forEach(function (src) { applyOne(slot, src); });
        });
      });
    });
  }
  var slots = document.querySelectorAll('.slot');
  slots.forEach(function (slot) {
    var b = slot.querySelector('.slot-body');
    if (b && /\bapp\b|phone/i.test(b.textContent)) slot.dataset.phone = '1';
  });
  var chain = Promise.resolve();
  slots.forEach(function (slot) { chain = chain.then(function () { return upgrade(slot); }); });
})();