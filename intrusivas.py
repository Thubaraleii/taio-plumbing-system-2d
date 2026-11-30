"""Classes das intrusivas (base litologia_processada, atualizacao 3011): corpo + grupo de Ti.
'+' = Alto-Ti (tons de verde) | '-' = Baixo-Ti (tons de azul-petroleo). Geometria: soleiras e fingers seguem a regra de
soleira (do relevo ate o topo da Serra Alta); diques descem como corpo vertical."""

# (chave, classe na base, rotulo, grupo geometrico, cor) -- ordem = ordem de desenho (os ultimos ficam por cima)
CLASSES = [
    ("soleira_alto", "Soleira +", "Soleira Alto-Ti", "Soleira", "#267300"),
    ("soleira_baixo", "Soleira -", "Soleira Baixo-Ti", "Soleira", "#00616B"),
    ("finger_alto", "Finger +", "Finger Alto-Ti", "Soleira", "#A3E96B"),
    ("dique_alto", "Dique +", "Dique Alto-Ti", "Dique", "#4CE600"),
    ("dique_baixo", "Dique -", "Dique Baixo-Ti", "Dique", "#3FA9B5"),
]
CHAVES = [c[0] for c in CLASSES]
ROTULOS = [c[2] for c in CLASSES]
CORES = [c[4] for c in CLASSES]
COR_ROTULO = dict(zip(ROTULOS, CORES))
GRUPO_ROTULO = {c[2]: c[3] for c in CLASSES}


def rotular(gdf):
    """Acrescenta a coluna 'unidade': rotulo da classe nas intrusivas, a formacao nas sedimentares."""
    mapa = {c[1]: c[2] for c in CLASSES}
    gdf = gdf.copy()
    gdf["unidade"] = [mapa[k] if t == "intrusiva" else f for k, t, f in zip(gdf["classe"], gdf["tipo"], gdf["formacao"])]
    return gdf


def uniao_por_classe(gdf):
    """{chave: geometria unida} (so classes presentes na base)."""
    saida = {}
    for chave, classe, _, _, _ in CLASSES:
        sub = gdf[(gdf["tipo"] == "intrusiva") & (gdf["classe"] == classe)]
        if len(sub):
            saida[chave] = sub.geometry.union_all()
    return saida
