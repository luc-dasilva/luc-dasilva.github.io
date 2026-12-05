/* Service worker do app (PWA). Existe para o site poder ser instalado; NÃO guarda
   páginas em cache (tudo vem da rede, como no navegador, e nada fica
   desatualizado). Sem conexão, abrir uma página mostra um aviso simples em vez do
   erro do navegador. Fica na raiz do site para valer para todas as páginas. */

self.addEventListener("install", function () {
  self.skipWaiting();
});

self.addEventListener("activate", function (event) {
  event.waitUntil(self.clients.claim());
});

var OFFLINE_HTML =
  '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">' +
  '<meta name="viewport" content="width=device-width, initial-scale=1">' +
  '<meta name="theme-color" content="#0C0C0C"><title>Sem conexão – Lucas da Silva</title>' +
  '<style>body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;' +
  'background:#0C0C0C;color:#EDEDED;font-family:"JetBrains Mono","Cascadia Code",monospace;text-align:center}' +
  'main{padding:2rem}h1{font-size:1.2rem;margin:0 0 .6rem}p{margin:0 0 1.4rem;line-height:1.6;font-size:.9rem}' +
  'button{font:inherit;font-weight:700;color:#EDEDED;background:#0037DA;border:1px solid #3A96DD;padding:.6rem 1.2rem}</style>' +
  '</head><body><main><h1>Sem conexão</h1><p>Verifique a internet e tente de novo.</p>' +
  '<button onclick="location.reload()">Tentar de novo</button></main></body></html>';

self.addEventListener("fetch", function (event) {
  var req = event.request;
  if (req.mode !== "navigate") return; // demais pedidos: o navegador resolve
  event.respondWith(
    fetch(req).catch(function () {
      return new Response(OFFLINE_HTML, {
        headers: { "Content-Type": "text/html; charset=utf-8" }
      });
    })
  );
});
