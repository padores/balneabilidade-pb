(function () {
  "use strict";
  var DIAS_ALERTA = 14; // quantos dias após a data do próximo relatório o site avisa que está defasado
  var dados = null;

  var $ = function (id) { return document.getElementById(id); };
  var norm = function (s) { return s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase(); };
  var fmtData = function (iso) { var p = iso.split("-"); return p[2] + "/" + p[1] + "/" + p[0]; };
  var dias = function (a, b) { return Math.floor((b - a) / 86400000); };
  var esc = function (s) { return s.replace(/[&<>"']/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]; }); };

  function cabecalho() {
    var b = dados.boletim;
    var imp = dados.pontos.filter(function (p) { return p.status === "impropria"; }).length;
    var prop = dados.pontos.length - imp;
    $("ficha-num").textContent = "nº " + b.numero;
    $("info-boletim").textContent = "Coletas de " + fmtData(b.amostragem_inicio) + " a " + fmtData(b.amostragem_fim) +
      ". Próximo relatório previsto para " + fmtData(b.proximo_relatorio) + ".";
    $("link-fonte").href = b.fonte_url;
    $("resumo").innerHTML =
      '<div class="n ok"><span class="num">' + prop + '</span><span class="rot">pontos próprios</span></div>' +
      '<div class="n ruim"><span class="num">' + imp + '</span><span class="rot">pontos impróprios</span></div>' +
      '<div class="n"><span class="num">' + dados.pontos.length + '</span><span class="rot">pontos no relatório</span></div>';
    $("regua").innerHTML = dados.pontos.map(function (p) { return '<i' + (p.status === "impropria" ? ' class="r"' : '') + '></i>'; }).join("");

    var hoje = new Date(); hoje.setHours(0, 0, 0, 0);
    var prox = new Date(b.proximo_relatorio + "T00:00:00");
    var atraso = dias(prox, hoje);
    var av = $("aviso-defasagem");
    if (atraso > DIAS_ALERTA) {
      av.hidden = false;
      av.textContent = "Atenção: estes dados têm mais de " + Math.floor(dias(new Date(b.amostragem_fim + "T00:00:00"), hoje)) +
        " dias e podem não refletir a situação atual. Consulte o relatório mais recente no site da SUDEMA antes de decidir entrar no mar.";
    } else {
      av.hidden = true;
    }
  }

  function popularMunicipios() {
    var sel = $("municipio");
    dados.ordem_municipios.forEach(function (m) {
      var o = document.createElement("option"); o.value = m; o.textContent = m; sel.appendChild(o);
    });
  }

  // Mapa (Leaflet): um marcador por posição; reflete os filtros da lista
  var mapa = null, camada = null, primeiraVez = true;
  function iniciarMapa() {
    if (!window.L) return; // sem biblioteca (offline): a lista continua funcionando
    $("secao-mapa").hidden = false;
    mapa = L.map("mapa", { scrollWheelZoom: false }).setView([-7.1, -34.85], 9);
    L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
      maxZoom: 18, attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
    }).addTo(mapa);
    camada = L.layerGroup().addTo(mapa);
    mapa.on("popupopen", function (e) {
      var b = e.popup.getElement().querySelector("button[data-praia]");
      if (!b) return;
      b.addEventListener("click", function () {
        $("busca").value = b.getAttribute("data-praia"); $("municipio").value = ""; $("situacao").value = "";
        desenhar(); mapa.closePopup(); $("resultado").scrollIntoView({ behavior: "smooth" });
      });
    });
  }
  function desenharMapa(lista) {
    if (!mapa) return;
    camada.clearLayers();
    var grupos = {};
    lista.forEach(function (p) { var k = p.lat + "," + p.lon; (grupos[k] = grupos[k] || []).push(p); });
    var pts = [];
    Object.keys(grupos).forEach(function (k) {
      var ps = grupos[k], ruim = ps.some(function (p) { return p.status === "impropria"; });
      var nome = ps[0].praia;
      var li = ps.map(function (p) {
        var ok = p.status === "propria";
        return '<li><span class="' + (ok ? "st-ok" : "st-ruim") + '">' + (ok ? "✔ Própria" : "✖ Imprópria") + '</span> · ' + esc(p.local) + '</li>';
      }).join("");
      var html = '<div class="pop"><h4>' + esc(nome) + '</h4><p>' + esc(ps[0].municipio) + ' · posição aproximada</p><ul>' + li +
        '</ul><button type="button" data-praia="' + esc(nome) + '">Ver na lista</button></div>';
      var icon = L.divIcon({ className: "", html: '<span class="pin ' + (ruim ? "ruim" : "ok") + '">' + (ruim ? "✖" : "✔") + '</span>',
        iconSize: ruim ? [38, 38] : [30, 30], iconAnchor: ruim ? [19, 19] : [15, 15], popupAnchor: [0, -16] });
      L.marker([ps[0].lat, ps[0].lon], { icon: icon, zIndexOffset: ruim ? 1000 : 0,
        title: nome + (ruim ? " – ponto impróprio" : " – própria") }).bindPopup(html).addTo(camada);
      pts.push([ps[0].lat, ps[0].lon]);
    });
    if (pts.length && (primeiraVez || lista.length < dados.pontos.length)) mapa.fitBounds(pts, { padding: [30, 30], maxZoom: 14 });
    else if (!pts.length) mapa.setView([-7.1, -34.85], 9);
    primeiraVez = false;
  }

  function desenhar() {
    var q = norm($("busca").value.trim());
    var mun = $("municipio").value, sit = $("situacao").value;
    var filtrados = dados.pontos.filter(function (p) {
      if (mun && p.municipio !== mun) return false;
      if (sit && p.status !== sit) return false;
      if (q && norm(p.praia + " " + p.local + " " + p.municipio).indexOf(q) === -1) return false;
      return true;
    });
    $("contagem").textContent = filtrados.length === 0
      ? "Nenhum ponto encontrado."
      : filtrados.length + (filtrados.length === 1 ? " ponto encontrado." : " pontos encontrados.");

    var html = "";
    if (!filtrados.length) {
      html = '<p class="vazio">Nenhum ponto encontrado. Tente outro nome ou limpe os filtros.</p>';
    }
    dados.ordem_municipios.forEach(function (m) {
      var doMun = filtrados.filter(function (p) { return p.municipio === m; });
      if (!doMun.length) return;
      html += '<h3 class="grupo">' + esc(m) + ' <small>' + doMun.length + (doMun.length === 1 ? ' ponto' : ' pontos') + '</small></h3>';
      doMun.forEach(function (p) {
        var ok = p.status === "propria";
        html += '<article class="item ' + p.status + '"><div>' +
          '<p class="praia">' + esc(p.praia) + '</p>' +
          '<p class="local">Ponto de coleta: ' + esc(p.local) + '</p></div>' +
          '<span class="selo ' + p.status + '">' + (ok ? "✔ Própria" : "✖ Imprópria – evite o banho") + '</span></article>';
      });
    });
    $("lista").innerHTML = html;
    desenharMapa(filtrados);
  }

  // Ajustes de leitura (tamanho do texto e contraste), lembrados no navegador
  var tam = 18;
  function aplicarTam() { document.documentElement.style.setProperty("--base", tam + "px"); }
  try {
    tam = parseInt(localStorage.getItem("bal_tam") || "18", 10) || 18;
    if (localStorage.getItem("bal_contraste") === "1") { document.body.classList.add("contraste"); $("contraste").setAttribute("aria-pressed", "true"); }
  } catch (e) {}
  aplicarTam();
  $("aMais").addEventListener("click", function () { tam = Math.min(28, tam + 2); aplicarTam(); try { localStorage.setItem("bal_tam", tam); } catch (e) {} });
  $("aMenos").addEventListener("click", function () { tam = Math.max(14, tam - 2); aplicarTam(); try { localStorage.setItem("bal_tam", tam); } catch (e) {} });
  $("contraste").addEventListener("click", function () {
    var on = document.body.classList.toggle("contraste");
    this.setAttribute("aria-pressed", on ? "true" : "false");
    try { localStorage.setItem("bal_contraste", on ? "1" : "0"); } catch (e) {}
  });

  var fl = $("flutuante");
  window.addEventListener("scroll", function () { fl.hidden = window.scrollY < 700; }, { passive: true });

  fetch("data/boletim.json").then(function (r) { return r.json(); }).then(function (d) {
    dados = d; cabecalho(); popularMunicipios(); iniciarMapa(); desenhar();
    ["busca", "municipio", "situacao"].forEach(function (id) { $(id).addEventListener("input", desenhar); });
  }).catch(function () {
    $("info-boletim").textContent = "Não foi possível carregar os dados. Consulte os relatórios diretamente no site da SUDEMA.";
  });
})();
