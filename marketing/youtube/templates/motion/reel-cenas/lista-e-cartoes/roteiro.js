      // Modelo · lista e cartões. Trocar as deixas e os textos.
      zoom(1.08, t("gancho", -0.6));

      // 1 · a lista acende item por item e tudo vira a frase de junção
      cena("#gF1", t("titulo", -0.15), f("fecha_cena1", 0.3));
      monta("tituloK", t("titulo"), 0.9);
      entra("#tF1s", { opacity: 0, y: 20 }, { opacity: 1, y: 0 }, t("subtitulo", -0.2), 0.6);
      const ICO = {
        doc: '<svg viewBox="0 0 24 24"><rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4h6v3H9z"/><path d="M9 12h6M9 16h4"/></svg>',
        chat: '<svg viewBox="0 0 24 24"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>',
        sorriso: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M8.5 14.5s1.3 2 3.5 2 3.5-2 3.5-2"/><path d="M9 9.5h.01M15 9.5h.01"/></svg>',
        etiqueta: '<svg viewBox="0 0 24 24"><path d="M20 12 12 20 4 12V4h8z"/><circle cx="8.5" cy="8.5" r="1.5"/></svg>',
        cartao: '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2.2"/><path d="M6 16c.6-1.6 1.7-2.4 3-2.4s2.4.8 3 2.4M14.5 10h4M14.5 13.5h3"/></svg>',
      };
      const OK = '<svg viewBox="0 0 24 24"><path d="m6 12 4 4 8-9"/></svg>';
      const ITENS = [["doc", "o primeiro item", "item1"], ["chat", "o segundo item", "item2"], ["sorriso", "o terceiro item", "item3"],
        ["etiqueta", "o quarto item", "item4"], ["cartao", "o quinto item", "item5"]];
      ITENS.forEach(([ic, txt, deixa], i) => {
        const d = el("div", { id: "it" + i, class: "cartao item", style: `top:${470 + i * 136}px` }, `<div class="ico">${ICO[ic]}</div><span class="t">${txt}</span><span class="ok">${OK}</span>`);
        $("lista").appendChild(d);
        entra(d, { opacity: 0, x: 160 }, { opacity: 1, x: 0 }, t(deixa, -0.1), 0.6);
        acende(d, t(deixa, -0.05));
        pop(d.querySelector(".ok"), t(deixa, 0.25), 0.4);
        const prox = ITENS[i + 1];
        apaga(d, prox ? t(prox[2], -0.05) : t("junta"));
      });
      sai("#tF1", t("junta", -0.15), 0.3, { opacity: 0, y: -20 });
      sai("#tF1s", t("junta", -0.15), 0.3, { opacity: 0, y: -20 });
      tl.set("#tF1b", { opacity: 1 }, t("junta"));
      linhas("#tF1b", t("junta"));
      monta("juntaK", t("chave_junta", -0.1), 0.8);
      ITENS.forEach((_, i) => acende("#it" + i, t("chave_junta", i * 0.05)));

      zoom(1.0, f("fecha_cena1", 0.3));
      zoom(1.08, t("zoom_a", 0.6));

      // 2 · dois cartões trocam de lugar: o segundo passa pra frente (vai até o fim da fala; o final em motion emenda)
      cena("#gF2", t("abre_cena2", -0.1), DURV);
      entra("#c1", { opacity: 0, x: 140 }, { opacity: 1, x: 0 }, t("abre_cena2", 0.1), 0.6);
      entra("#c2", { opacity: 0, x: 140 }, { opacity: 1, x: 0 }, t("abre_cena2", 0.25), 0.6);
      tl.set("#tF2", { opacity: 1 }, 0);
      tl.set("#tF2 .p", { yPercent: 110 }, 0);
      linhas("#tF2", t("titulo2", -0.1));
      monta("chave2K", t("chave2", -0.05), 0.8);
      tl.to("#c2", { y: -176, duration: 0.7, ease: "expo.inOut" }, t("titulo2", -0.2))
        .to("#c1", { y: 176, opacity: 0.55, duration: 0.7, ease: "expo.inOut" }, t("titulo2", -0.2));
      acende("#c2", t("titulo2"));
      pop("#seloC", t("chave2", 0.15), 0.45);
      tl.to("#c2", { scale: 1.04, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, t("final"));
