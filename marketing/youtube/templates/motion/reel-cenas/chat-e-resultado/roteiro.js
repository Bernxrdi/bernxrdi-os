      // Modelo · chat e resultado. Rosto no começo, no meio e no fim; duas cenas cheias. Trocar as deixas e os textos.
      zoom(1.08, t("gancho"));
      zoom(1.0, t("gancho_fim"));

      // 1 · o chat: a mensagem chega → a frase da cena monta → a resposta é digitada e enviada
      cena("#gB1", t("abre_cena1", -0.15), t("fecha_cena1", -0.05)); // segura a mensagem enviada um pouco depois de chegar
      entra("#chat1", { opacity: 0, y: 60 }, { opacity: 1, y: 0 }, t("abre_cena1", 0.1), 0.7);
      pop("#b1", t("abre_cena1", 0.35));
      tl.set("#tB1", { opacity: 1 }, t("titulo1", -0.1));
      linhas("#tB1", t("titulo1", -0.1));
      monta("chave1K", t("chave1", -0.05), 0.8);
      tl.set("#ph1", { opacity: 0 }, t("digita"));
      digita("dig1", "a resposta que ele digita e envia", t("digita"), f("envia", -0.15));
      clica(932, 1108, f("envia", -0.75), f("envia"));
      tl.set("#dig1", { display: "none" }, f("envia", 0.08)).set("#ph1", { opacity: 1 }, f("envia", 0.08));
      entra("#b2", { opacity: 0, y: 260, scale: 0.9 }, { opacity: 1, y: 0, scale: 1 }, f("envia", 0.06), 0.55);

      zoom(1.08, t("fecha_cena1", -0.06));

      // 2 · a resposta do outro lado e o cartão do resultado, com a barra enchendo
      cena("#gB2", t("abre_cena2", -0.12), f("fecha_cena2", 0.3));
      pop("#b3", t("resposta", -0.05));
      tl.set("#tB2 .p", { yPercent: 110 }, 0);
      linhas("#tB2", t("titulo2"));
      monta("chave2K", t("chave2", -0.05), 0.8);
      tl.to("#b3", { opacity: 0.45, duration: 0.4 }, t("titulo2"));
      entra("#resultado", { opacity: 0, y: 80, rotationX: 18, transformPerspective: 1600 }, { opacity: 1, y: 0, rotationX: 0 }, t("titulo2", 0.1), 0.8);
      acende("#resultado", t("titulo2", 0.4));
      entra("#barraV", { scaleX: 0 }, { scaleX: 1 }, t("barra", -0.1), 1.1, "power2.out"); // a barra enche (sem número na tela, se ele não falou o número)
      entra("#linhaD", { opacity: 0, y: 20 }, { opacity: 1, y: 0 }, t("detalhe", -0.1), 0.5);

      // rosto até o fim, com punch-in nas frases fortes
      zoom(1.0, f("fecha_cena2", 0.3));
      zoom(1.08, t("zoom_a"));
      zoom(1.0, t("zoom_b"));
      zoom(1.08, t("zoom_c"));
