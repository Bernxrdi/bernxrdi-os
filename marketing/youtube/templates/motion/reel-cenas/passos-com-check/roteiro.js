      // Modelo · passos com check. Rosto no gancho, cena nos dois passos, rosto na frase final. Trocar as deixas e os textos.
      zoom(1.08, t("gancho"));
      cena("#gE", t("passo1", -0.15), f("fecha_cena", 0.25));
      tl.set("#tE .p", { yPercent: 110 }, 0);
      linhas("#tE", t("passo1", -0.05));
      monta("tituloK", t("passo1", 0.1), 0.8);
      entra("#e1", { opacity: 0, x: 160 }, { opacity: 1, x: 0 }, t("passo1"), 0.6);
      acende("#e1", t("check1"));
      pop("#e1 .ok", t("check1", 0.2), 0.4);
      entra("#e2", { opacity: 0, x: 160 }, { opacity: 1, x: 0 }, t("passo2"), 0.6);
      apaga("#e1", t("passo2"));
      acende("#e2", t("check2"));
      pop("#e2 .ok", t("check2", 0.25), 0.4);
      zoom(1.0, f("fecha_cena", 0.25));
      zoom(1.08, t("final"));
