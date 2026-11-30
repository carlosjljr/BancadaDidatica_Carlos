# =====================================================================
# PROJ 1 - ENSAIO 3: FAIXA DE LARGURA DE PULSO E FUNCAO DE COMANDO
# =====================================================================
# Cole numa celula do Colab e rode. Nao depende dos outros modulos.
#
# Dados: as seis passadas de cada limite e de cada marca (0, 90 e 180
# graus) das seis unidades SG90, em microssegundos, anotadas a mao e
# conferidas com o registro da porta serial, em duas montagens: com o
# braco de fabrica (DADOS) e com o extensor novo do MEE10 (DADOS_NOVO).
#
# Para cada unidade:
#   1) estatisticas de cada item (media inteira, minimo, maximo, desvio
#      padrao, desvio maximo em relacao a media e repetibilidade = 3s);
#   2) reta theta = a*u + b ajustada por minimos quadrados as 18 marcas;
#   3) funcao de comando u = u0 + theta/a, com u0 = -b/a, e o pulso que
#      a unidade exige em 0, 45, 90, 135 e 180 graus.
# A comparacao entre as montagens traz, por unidade, a diferenca das
# medias dos limites e das marcas e a funcao de comando com o extensor novo.
# A figura traz (a) esses pulsos, com o mapa nominal da biblioteca Servo
# (544 us para 0 grau e 2400 us para 180 graus) e o de Di Pasquo (2021),
# e (b) a diferenca de cada unidade para o mapa nominal, em us.
# =====================================================================
import os


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


DADOS = {                           # braço de fábrica
    "SG01": {"LI": [415, 420, 415, 415, 425, 425], "LS": [2560, 2565, 2570, 2565, 2570, 2570],
             0: [595, 595, 590, 605, 590, 595], 90: [1545, 1555, 1555, 1545, 1550, 1540],
             180: [2525, 2535, 2520, 2535, 2540, 2535]},
    "SG02": {"LI": [420, 425, 420, 420, 420, 420], "LS": [2565] * 6,
             0: [480, 475, 475, 485, 485, 465], 90: [1410, 1420, 1410, 1405, 1425, 1425],
             180: [2435, 2420, 2420, 2430, 2430, 2430]},
    "SG03": {"LI": [360, 370, 355, 355, 350, 350], "LS": [2615, 2625, 2630, 2630, 2630, 2625],
             0: [505, 500, 500, 495, 500, 505], 90: [1445, 1455, 1465, 1470, 1450, 1460],
             180: [2460, 2465, 2460, 2455, 2465, 2470]},
    "SG04": {"LI": [425, 420, 425, 425, 425, 425], "LS": [2570] * 6,
             0: [545, 540, 540, 540, 540, 540], 90: [1455, 1465, 1440, 1450, 1450, 1460],
             180: [2445, 2445, 2440, 2440, 2440, 2440]},
    "SG05": {"LI": [415] * 6, "LS": [2570] * 6,
             0: [550, 555, 560, 570, 560, 565], 90: [1530, 1545, 1540, 1535, 1525, 1535],
             180: [2500, 2505, 2520, 2510, 2495, 2500]},
    "SG06": {"LI": [350] * 6, "LS": [2620, 2630, 2625, 2620, 2620, 2620],
             0: [430, 425, 425, 435, 430, 425], 90: [1445, 1440, 1445, 1445, 1435, 1440],
             180: [2450, 2455, 2455, 2470, 2445, 2450]},
}
DADOS_NOVO = {                      # extensor novo do MEE10 no lugar do braço de fábrica
    "SG01": {"LI": [420] * 6, "LS": [2565, 2570, 2570, 2570, 2570, 2570],
             0: [540, 540, 530, 540, 540, 540], 90: [1490, 1485, 1490, 1480, 1485, 1485],
             180: [2460, 2455, 2455, 2460, 2460, 2460]},
    "SG02": {"LI": [415, 420, 420, 420, 420, 420], "LS": [2565] * 6,
             0: [535, 525, 520, 520, 520, 520], 90: [1475, 1470, 1485, 1490, 1495, 1490],
             180: [2465] * 6},
    "SG03": {"LI": [355, 360, 360, 360, 355, 355], "LS": [2630] * 6,
             0: [540, 535, 545, 540, 540, 540], 90: [1510, 1495, 1495, 1500, 1495, 1495],
             180: [2520, 2505, 2510, 2510, 2510, 2510]},
    "SG04": {"LI": [415, 420, 420, 415, 420, 420], "LS": [2570] * 6,
             0: [570, 575, 570, 575, 575, 575], 90: [1500, 1505, 1505, 1500, 1500, 1500],
             180: [2470, 2465, 2470, 2470, 2470, 2470]},
    "SG05": {"LI": [415] * 6, "LS": [2570] * 6,
             0: [515, 520, 525, 515, 520, 520], 90: [1480, 1485, 1485, 1485, 1485, 1485],
             180: [2445, 2435, 2445, 2445, 2445, 2445]},
    "SG06": {"LI": [355, 350, 350, 355, 355, 355], "LS": [2640, 2635, 2635, 2635, 2635, 2635],
             0: [510, 505, 505, 505, 510, 505], 90: [1500, 1505, 1500, 1500, 1500, 1500],
             180: [2495, 2485, 2495, 2500, 2495, 2495]},
}
ALVOS = (0, 45, 90, 135, 180)
U_MIN, U_MAX = 544.0, 2400.0                 # mapa nominal da biblioteca Servo
DP_MIN, DP_MAX = 600.0, 2400.0               # faixa medida por Di Pasquo (2021)
PASTA_SAIDA = "/content/drive/MyDrive/CTG_UFPE/PROJETOS/PROJ 1/RESULTADOS/ENSAIO 3"
FORMATOS = ("png", "pdf")
CORES = ("#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300")
MARCADORES = ("o", "s", "^", "D", "v", "P")


plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 300, "savefig.bbox": "tight",
    "font.size": 9, "axes.labelsize": 9, "legend.fontsize": 8,
    "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.grid": True, "grid.linestyle": "--", "grid.linewidth": 0.4, "grid.alpha": 0.6,
})




def pulso_nominal(theta):
    """Equacao 1: mapa nominal da funcao write()."""
    return U_MIN + np.asarray(theta, float) * (U_MAX - U_MIN) / 180.0




def pulso_di_pasquo(theta):
    """Mapa linear pela faixa de 600 us a 2400 us medida por Di Pasquo (2021)."""
    return DP_MIN + np.asarray(theta, float) * (DP_MAX - DP_MIN) / 180.0




def estatisticas(dados=DADOS):
    """Tabelas 5 e 6: estatisticas de cada item de cada unidade."""
    linhas = []
    for unidade, itens in dados.items():
        for item in ("LI", 0, 90, 180, "LS"):
            v = np.asarray(itens[item], float)
            media = v.mean()
            s = v.std(ddof=1)
            linhas.append({"unidade": unidade, "item": item if isinstance(item, str) else f"{item}°",
                           "media": int(np.floor(media + 0.5)), "min": int(v.min()), "max": int(v.max()),
                           "s": round(s, 1), "desvio_max": round(np.max(np.abs(v - media)), 1),
                           "RP": round(3 * s, 1)})
    return pd.DataFrame(linhas)




def ajustar_reta(itens):
    """theta = a*u + b pelas 18 marcas (6 passadas de 0, 90 e 180 graus)."""
    u = np.concatenate([itens[0], itens[90], itens[180]]).astype(float)
    theta = np.repeat([0.0, 90.0, 180.0], [len(itens[0]), len(itens[90]), len(itens[180])])
    a, b = np.polyfit(u, theta, 1)
    return a, b




def funcoes_de_comando(dados=DADOS):
    """Tabela 7: reta de cada unidade e pulso exigido nos cinco alvos."""
    linhas = []
    for unidade, itens in dados.items():
        a, b = ajustar_reta(itens)
        u0 = -b / a
        linha = {"unidade": unidade, "a": a, "b": b, "u0": u0, "us_por_grau": 1 / a}
        for alvo in ALVOS:
            # writeMicroseconds() recebe inteiros: arredonda ao mais proximo
            linha[f"u({alvo})"] = int(np.floor(u0 + alvo / a + 0.5))
        linhas.append(linha)
    for nome, u_min, u_max, func in (("Equação 1", U_MIN, U_MAX, pulso_nominal),
                                     ("Di Pasquo (2021)", DP_MIN, DP_MAX, pulso_di_pasquo)):
        a_r = 180.0 / (u_max - u_min)
        ref = {"unidade": nome, "a": a_r, "b": -u_min * a_r, "u0": u_min, "us_por_grau": 1 / a_r}
        for alvo in ALVOS:
            ref[f"u({alvo})"] = int(np.floor(func(alvo) + 0.5))
        linhas.append(ref)
    return pd.DataFrame(linhas)




def comparar_extensores():
    """Tabela 8: extensor novo menos braco de fabrica, por unidade, e funcao com o extensor novo."""
    linhas = []
    for unidade in DADOS:
        fab, novo = DADOS[unidade], DADOS_NOVO[unidade]
        a_fab, _ = ajustar_reta(fab)
        a_novo, b_novo = ajustar_reta(novo)
        dif = {item: np.mean(novo[item]) - np.mean(fab[item]) for item in ("LI", "LS", 0, 90, 180)}
        linhas.append({"unidade": unidade,
                       **{f"d_{item}" if isinstance(item, str) else f"d_{item}°": int(np.floor(v + 0.5))
                          for item, v in dif.items()},
                       "d_medio_graus": round(a_fab * np.mean([dif[0], dif[90], dif[180]]), 1),
                       "u0_novo": int(np.floor(-b_novo / a_novo + 0.5)),
                       "us_por_grau_novo": round(1 / a_novo, 2),
                       "variacao_ganho_pct": round(100 * (a_novo - a_fab) / a_fab, 1)})
    return pd.DataFrame(linhas)




def dispersao_entre_unidades(dados):
    """Diferenca entre a maior e a menor unidade nas marcas medias e em u0 [us]."""
    medias = np.array([[np.mean(it[k]) for k in (0, 90, 180)] for it in dados.values()])
    u0 = np.array([-b / a for a, b in (ajustar_reta(it) for it in dados.values())])
    return {**{f"{k}°": int(round(v)) for k, v in zip((0, 90, 180), medias.max(0) - medias.min(0))},
            "u0": round(float(u0.max() - u0.min()), 1)}




def figura_comando(tabela):
    """(a) pulso exigido por unidade, com o mapa nominal e o de Di Pasquo (2021);
    (b) diferenca de cada unidade para o mapa nominal (Equacao 1), em us."""
    from matplotlib.ticker import MultipleLocator
    referencias = ("Equação 1", "Di Pasquo (2021)")
    unidades = tabela[~tabela["unidade"].isin(referencias)]
    nominal = pulso_nominal(ALVOS)
    fig, (ea, eb) = plt.subplots(2, 1, figsize=(6.3, 5.0), sharex=True, layout="constrained",
                                 gridspec_kw={"height_ratios": (3, 2)})
    for (_, linha), cor, marca in zip(unidades.iterrows(), CORES, MARCADORES):
        pulsos = np.array([linha[f"u({alvo})"] for alvo in ALVOS], float)
        ea.plot(ALVOS, pulsos, color=cor, marker=marca, ms=3.5, lw=0.9, label=linha["unidade"])
        eb.plot(ALVOS, pulsos - nominal, color=cor, marker=marca, ms=3.5, lw=0.9)
    # referencias: Equacao 1 tracejada (em b, o proprio zero) e Di Pasquo pontilhada
    ea.plot(ALVOS, nominal, color="0.15", ls="--", lw=1.1, label="Equação 1")
    ea.plot(ALVOS, pulso_di_pasquo(ALVOS), color="0.15", ls=":", lw=1.4, label="Di Pasquo (2021)")
    eb.axhline(0.0, color="0.15", ls="--", lw=1.1)
    eb.plot(ALVOS, pulso_di_pasquo(ALVOS) - nominal, color="0.15", ls=":", lw=1.4)


    ea.set_ylim(300, 2700)
    ea.yaxis.set_major_locator(MultipleLocator(300))
    ea.yaxis.set_minor_locator(MultipleLocator(100))
    eb.set_ylim(-150, 150)
    eb.yaxis.set_major_locator(MultipleLocator(50))
    eb.yaxis.set_minor_locator(MultipleLocator(10))
    for eixo, rotulo, letra in ((ea, "Pulso de comando [µs]", "(a)"),
                                (eb, "Diferença para a Equação 1 [µs]", "(b)")):
        eixo.set_xlim(-5, 185)
        eixo.xaxis.set_major_locator(MultipleLocator(45))
        eixo.xaxis.set_minor_locator(MultipleLocator(15))
        eixo.grid(which="major", ls="--", lw=0.5, alpha=0.7)
        eixo.grid(which="minor", ls=":", lw=0.4, alpha=0.5)
        eixo.set_ylabel(rotulo)
        eixo.set_title(letra, fontsize=9, loc="left")
        for lado in ("top", "right"):
            eixo.spines[lado].set_visible(False)
    eb.set_xlabel("Ângulo desejado [°]")
    fig.legend(*ea.get_legend_handles_labels(), loc="outside lower center", ncol=4,
               frameon=False, handlelength=2.2, columnspacing=1.2)
    return fig




def salvar(fig, nome):
    try:
        os.makedirs(PASTA_SAIDA, exist_ok=True)
        pasta = PASTA_SAIDA
    except OSError:
        pasta = "."
    for formato in FORMATOS:
        fig.savefig(os.path.join(pasta, f"{nome}.{formato}"), format=formato)
    plt.show()
    plt.close(fig)




def executar_ensaio3():
    try:                                    # no Colab, monta o Drive
        from google.colab import drive
        drive.mount("/content/drive")
    except ImportError:
        global PASTA_SAIDA
        PASTA_SAIDA = "."


    estat = estatisticas()
    print("=== TABELA 5: ESTATISTICAS POR ITEM, BRACO DE FABRICA [us] ===")
    print(estat.to_string(index=False))
    estat_novo = estatisticas(DADOS_NOVO)
    print("\n=== TABELA 6: ESTATISTICAS POR ITEM, EXTENSOR NOVO [us] ===")
    print(estat_novo.to_string(index=False))


    comando = funcoes_de_comando()
    vista = comando.copy()
    vista["a"] = vista["a"].round(5)
    vista["b"] = vista["b"].round(2)
    vista["u0"] = vista["u0"].round(1)
    vista["us_por_grau"] = vista["us_por_grau"].round(2)
    print("\n=== TABELA 7: FUNCAO DE COMANDO u = u0 + theta/a E PULSOS [us] ===")
    print(vista.to_string(index=False))


    unidades = comando[~comando["unidade"].isin(("Equação 1", "Di Pasquo (2021)"))]
    pulsos = unidades[[f"u({alvo})" for alvo in ALVOS]].to_numpy(float)
    print("\nDiferença entre a maior e a menor unidade, por alvo [us]:",
          {alvo: int(v) for alvo, v in zip(ALVOS, pulsos.max(0) - pulsos.min(0))})
    print("Diferença para a Equação 1, por unidade e alvo [us]:")
    for (_, linha), dif in zip(unidades.iterrows(), pulsos - pulso_nominal(ALVOS)):
        print(f"  {linha['unidade']}: " + ", ".join(f"{v:+.0f}" for v in dif))
    for nome, func in (("nominal", pulso_nominal), ("de Di Pasquo (2021)", pulso_di_pasquo)):
        print(f"Ângulo atingido com o pulso {nome} [°]:")
        for _, linha in unidades.iterrows():
            atingido = linha["a"] * func(ALVOS) + linha["b"]
            print(f"  {linha['unidade']}: " + ", ".join(f"{v:.1f}" for v in atingido))


    comparacao = comparar_extensores()
    print("\n=== TABELA 8: EXTENSOR NOVO MENOS BRACO DE FABRICA [us] E FUNCAO COM O EXTENSOR NOVO ===")
    print(comparacao.to_string(index=False))
    for nome, dados in (("braço de fábrica", DADOS), ("extensor novo", DADOS_NOVO)):
        print(f"Diferença entre a maior e a menor unidade, {nome} [us]:", dispersao_entre_unidades(dados))


    salvar(figura_comando(comando), "ensaio3_funcao_de_comando")
    for nome, tabela in (("ensaio3_estatisticas", estat), ("ensaio3_estatisticas_extensor_novo", estat_novo),
                         ("ensaio3_funcao_de_comando", comando), ("ensaio3_comparacao_extensores", comparacao)):
        tabela.to_csv(os.path.join(PASTA_SAIDA, f"{nome}.csv"), index=False, sep=";", decimal=",")
    return {"estatisticas": estat, "estatisticas_novo": estat_novo, "comando": comando,
            "comparacao": comparacao}




RESULTADOS_ENSAIO3 = executar_ensaio3()
