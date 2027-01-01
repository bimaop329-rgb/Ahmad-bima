// loads the plain helpers of lib.js before anything that uses them
await new Promise((ok, no) => { const s = document.createElement('script'); s.src = '/engine/short/lib.js'; s.onload = ok; s.onerror = no; document.head.append(s); });
