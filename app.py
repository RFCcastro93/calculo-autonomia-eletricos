import streamlit as st

# ============================================================
# CONFIGURAÇÕES
# ============================================================

# Média de autonomia:
# A cada 2,1 km = 1% de bateria consumida
MEDIA_KM_POR_1_PORCENTO = 2.1

# Reserva mínima desejada
LIMITE_BATERIA = 10.0


# ============================================================
# LINHAS
# ============================================================

LINHAS = {
    "546A - 10": {
        "ida": 12.557,
        "volta": 13.329
    },

    "546A - 31": {
        "ida": 9.449,
        "volta": 10.479
    },

    "517J - 10": {
        "ida": 17.026,
        "volta": 17.114
    },

    "5701 - 10": {
        "ida": 11.405,
        "volta": 14.052
    },

    "5752 - 10": {
        "ida": 9.336,
        "volta": 10.054
    },

    "5012 - 10": {
        "ida": 14.421,
        "volta": 14.995
    },

    "5127 - 10": {
        "ida": 11.751,
        "volta": 12.103
    },

    "5757 - 51": {
        "ida": 12.696,
        "volta": 13.716
    },

    "5013 - 10": {
        "ida": 15.067,
        "volta": 15.266
    },

    "5123 - 10": {
        "ida": 14.014,
        "volta": 13.612
    },

    "546T - 10": {
        "ida": 13.843,
        "volta": 14.826
    }
}


# ============================================================
# CONFIGURAÇÃO DA PÁGINA
# ============================================================

st.set_page_config(
    page_title="Cálculo de Autonomia",
    page_icon="🔋",
    layout="centered"
)


# ============================================================
# TÍTULO
# ============================================================

st.title("🔋 Cálculo de Autonomia")

st.caption(
    "Cálculo de bateria e viagens possíveis por linha."
)

st.divider()


# ============================================================
# BATERIA ATUAL
# ============================================================

bateria_atual = st.number_input(
    "🔋 Porcentagem atual da bateria (%)",
    min_value=0.0,
    max_value=100.0,
    value=80.0,
    step=1.0
)


# ============================================================
# ESCOLHA DA LINHA
# ============================================================

linha = st.selectbox(
    "🚌 Escolha a linha",
    list(LINHAS.keys())
)


# ============================================================
# DADOS DA LINHA
# ============================================================

dados = LINHAS[linha]

km_ida = dados["ida"]
km_volta = dados["volta"]

# Soma da ida + volta
km_total = km_ida + km_volta


# ============================================================
# CÁLCULO DO CONSUMO
# ============================================================

# Exemplo:
#
# 25,886 km ÷ 2,1
# = 12,33% de bateria consumida
#

consumo_por_ciclo = (
    km_total / MEDIA_KM_POR_1_PORCENTO
)


# ============================================================
# BATERIA ESPERADA APÓS 1 CICLO
# ============================================================

bateria_esperada = (
    bateria_atual - consumo_por_ciclo
)


# ============================================================
# VIAGENS POSSÍVEIS
# ============================================================

# Quantidade de ciclos usando toda a bateria
if consumo_por_ciclo > 0:

    viagens_teoricas = (
        bateria_atual / consumo_por_ciclo
    )

else:

    viagens_teoricas = 0


# ============================================================
# VIAGENS MANTENDO 10% DE RESERVA
# ============================================================

bateria_disponivel = (
    bateria_atual - LIMITE_BATERIA
)


if bateria_disponivel > 0:

    viagens_com_reserva = (
        bateria_disponivel / consumo_por_ciclo
    )

else:

    viagens_com_reserva = 0


# Número de viagens completas
viagens_completas = int(
    viagens_com_reserva
)


# ============================================================
# DADOS DA LINHA
# ============================================================

st.subheader(f"🚌 Linha {linha}")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "KM Ida",
        f"{km_ida:.3f} km"
    )

with col2:

    st.metric(
        "KM Volta",
        f"{km_volta:.3f} km"
    )

with col3:

    st.metric(
        "KM Ciclo",
        f"{km_total:.3f} km"
    )


st.divider()


# ============================================================
# CONSUMO ESTIMADO
# ============================================================

st.subheader("📊 Consumo estimado")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Consumo por ciclo",
        f"{consumo_por_ciclo:.2f}%"
    )

with col2:

    st.metric(
        "Média utilizada",
        "2,1 km / 1%"
    )


st.divider()


# ============================================================
# BATERIA ESPERADA
# ============================================================

st.subheader("🔋 Valor esperado da bateria")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Bateria atual",
        f"{bateria_atual:.2f}%"
    )

with col2:

    st.metric(
        "Consumo de 1 ciclo",
        f"-{consumo_por_ciclo:.2f}%"
    )


# Resultado principal
st.metric(
    "🔋 Bateria esperada após 1 ciclo",
    f"{bateria_esperada:.2f}%"
)


st.divider()


# ============================================================
# ALERTA DE AUTONOMIA
# ============================================================

if bateria_esperada < LIMITE_BATERIA:

    st.error(
        f"""
        🚨 ALERTA DE AUTONOMIA

        Após uma viagem completa de ida + volta,
        a bateria esperada será de:

        **{bateria_esperada:.2f}%**

        ⚠️ O resultado está abaixo do limite mínimo
        de **{LIMITE_BATERIA:.0f}%**.
        """
    )

else:

    st.success(
        f"""
        🟢 AUTONOMIA DENTRO DO ESPERADO

        Após uma viagem completa de ida + volta,
        a bateria esperada será de:

        **{bateria_esperada:.2f}%**
        """
    )


st.divider()


# ============================================================
# VIAGENS POSSÍVEIS
# ============================================================

st.subheader("🚌 Viagens possíveis")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Viagens teóricas",
        f"{viagens_teoricas:.2f}"
    )

with col2:

    st.metric(
        "Viagens completas",
        f"{viagens_completas}"
    )


st.info(
    f"""
    🔋 Considerando uma reserva mínima de
    **{LIMITE_BATERIA:.0f}% de bateria**,

    o veículo consegue realizar aproximadamente:

    **{viagens_com_reserva:.2f} ciclos de ida + volta**

    Isso representa:

    **{viagens_completas} viagens completas**
    mantendo a reserva mínima.
    """
)


st.divider()


# ============================================================
# RESUMO
# ============================================================

st.subheader("📋 Resumo")

st.write(f"🚌 **Linha:** {linha}")

st.write(
    f"🔋 **Bateria atual:** {bateria_atual:.2f}%"
)

st.write(
    f"📏 **KM por ciclo:** {km_total:.3f} km"
)

st.write(
    f"📊 **Consumo por ciclo:** {consumo_por_ciclo:.2f}%"
)

st.write(
    f"🔋 **Bateria esperada após 1 ciclo:** "
    f"{bateria_esperada:.2f}%"
)

st.write(
    f"🚌 **Viagens completas mantendo 10% de reserva:** "
    f"{viagens_completas}"
)


# ============================================================
# RODAPÉ
# ============================================================

st.divider()

st.caption(
    "Média atual: 2,1 km por 1% de bateria | "
    "Reserva mínima: 10%"
)