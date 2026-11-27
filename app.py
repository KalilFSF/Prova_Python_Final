import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Atividade | Prova", page_icon="📊", layout="wide")

path = r"numero_veiculos.csv"

tabela = pd.read_csv(path, sep = ",", encoding="utf-8", header= 0)

df2 = pd.DataFrame(tabela)

# CORES: altere os códigos hexadecimais para mudar a identidade dos bairros.
CORES_BAIRROS = {"Taquaril": "#FF6B6B", "Santa Ines": "#00F5D4"}

# DADOS DO ARQUIVO modelo.py
# Para usar outro conjunto de dados, substitua esta lista ou carregue um CSV/Excel.
dados = [
    {"NOMEUP": "Taquaril", "ANO": 1994, "SERIE": "SERIE HISTORICA", "IQVU": 0.412, "Educacao": 0.39, "Saude": 0.42, "Habitacao": 0.45, "Infraestrutura": 0.38, "Cultura": 0.42},
    {"NOMEUP": "Taquaril", "ANO": 2000, "SERIE": "SERIE HISTORICA", "IQVU": 0.448, "Educacao": 0.43, "Saude": 0.45, "Habitacao": 0.48, "Infraestrutura": 0.42, "Cultura": 0.46},
    {"NOMEUP": "Taquaril", "ANO": 2006, "SERIE": "SERIE HISTORICA", "IQVU": 0.485, "Educacao": 0.47, "Saude": 0.49, "Habitacao": 0.51, "Infraestrutura": 0.46, "Cultura": 0.49},
    {"NOMEUP": "Taquaril", "ANO": 2010, "SERIE": "SERIE HISTORICA", "IQVU": 0.512, "Educacao": 0.50, "Saude": 0.52, "Habitacao": 0.54, "Infraestrutura": 0.49, "Cultura": 0.51},
    {"NOMEUP": "Taquaril", "ANO": 2012, "SERIE": "SERIE HISTORICA", "IQVU": 0.530, "Educacao": 0.52, "Saude": 0.54, "Habitacao": 0.55, "Infraestrutura": 0.51, "Cultura": 0.53},
    {"NOMEUP": "Taquaril", "ANO": 2014, "SERIE": "SERIE HISTORICA", "IQVU": 0.549, "Educacao": 0.54, "Saude": 0.55, "Habitacao": 0.57, "Infraestrutura": 0.53, "Cultura": 0.55},
    {"NOMEUP": "Taquaril", "ANO": 2016, "SERIE": "SERIE HISTORICA", "IQVU": 0.568, "Educacao": 0.56, "Saude": 0.57, "Habitacao": 0.59, "Infraestrutura": 0.55, "Cultura": 0.57},
    {"NOMEUP": "Santa Ines", "ANO": 1994, "SERIE": "SERIE HISTORICA", "IQVU": 0.615, "Educacao": 0.63, "Saude": 0.60, "Habitacao": 0.64, "Infraestrutura": 0.61, "Cultura": 0.59},
    {"NOMEUP": "Santa Ines", "ANO": 2000, "SERIE": "SERIE HISTORICA", "IQVU": 0.642, "Educacao": 0.66, "Saude": 0.63, "Habitacao": 0.66, "Infraestrutura": 0.64, "Cultura": 0.62},
    {"NOMEUP": "Santa Ines", "ANO": 2006, "SERIE": "SERIE HISTORICA", "IQVU": 0.678, "Educacao": 0.69, "Saude": 0.67, "Habitacao": 0.70, "Infraestrutura": 0.67, "Cultura": 0.66},
    {"NOMEUP": "Santa Ines", "ANO": 2010, "SERIE": "SERIE HISTORICA", "IQVU": 0.705, "Educacao": 0.72, "Saude": 0.70, "Habitacao": 0.72, "Infraestrutura": 0.69, "Cultura": 0.69},
    {"NOMEUP": "Santa Ines", "ANO": 2012, "SERIE": "SERIE HISTORICA", "IQVU": 0.721, "Educacao": 0.74, "Saude": 0.71, "Habitacao": 0.74, "Infraestrutura": 0.71, "Cultura": 0.70},
    {"NOMEUP": "Santa Ines", "ANO": 2014, "SERIE": "SERIE HISTORICA", "IQVU": 0.739, "Educacao": 0.75, "Saude": 0.73, "Habitacao": 0.76, "Infraestrutura": 0.73, "Cultura": 0.72},
    {"NOMEUP": "Santa Ines", "ANO": 2016, "SERIE": "SERIE HISTORICA", "IQVU": 0.756, "Educacao": 0.77, "Saude": 0.75, "Habitacao": 0.78, "Infraestrutura": 0.74, "Cultura": 0.74},
    # Registros extras: permanecem fora da análise após o filtro da atividade.
    {"NOMEUP": "Taquaril", "ANO": 2016, "SERIE": "NOVA SERIE", "IQVU": 0.510, "Educacao": 0.50, "Saude": 0.51, "Habitacao": 0.52, "Infraestrutura": 0.50, "Cultura": 0.52},
    {"NOMEUP": "Santa Ines", "ANO": 2016, "SERIE": "NOVA SERIE", "IQVU": 0.710, "Educacao": 0.72, "Saude": 0.70, "Habitacao": 0.71, "Infraestrutura": 0.70, "Cultura": 0.72},
    {"NOMEUP": "Centro", "ANO": 2016, "SERIE": "SERIE HISTORICA", "IQVU": 0.812, "Educacao": 0.80, "Saude": 0.82, "Habitacao": 0.81, "Infraestrutura": 0.83, "Cultura": 0.80},
]

df = pd.DataFrame(dados)

# FILTRO OBRIGATÓRIO: somente Taquaril, Santa Inês e série histórica.
df_filtrado = df[
    (df["NOMEUP"].isin(["Taquaril", "Santa Ines"])) &
    (df["SERIE"] == "SERIE HISTORICA")
].copy()

df_tabela = df_filtrado[["NOMEUP", "ANO", "IQVU"]].copy()

df_filtrado2 = df2[
    (df2["id_municipio_nome"].isin(["Belo Horizonte", "Betim", "Contagem"])) &
    (df2["mes"].isin([12]))
].copy()

df_tabela2 = df_filtrado2[["id_municipio_nome", "tipo_veiculo", "quantidade"]].copy()

# DataFrames auxiliares solicitados nas questões 4, 5 e 6.
dimensoes = {
    "Educação": "Educacao",
    "Saúde": "Saude",
    "Habitação": "Habitacao",
    "Infraestrutura": "Infraestrutura",
    "Cultura": "Cultura",
}
dados_empilhado = df_filtrado[df_filtrado["ANO"] == 2016].melt(
    id_vars=["NOMEUP"], value_vars=list(dimensoes.values()),
    var_name="Dimensao", value_name="Valor"
)
dados_empilhado["Dimensao"] = dados_empilhado["Dimensao"].map(
    {v: k for k, v in dimensoes.items()}
)
dados_empilhado = dados_empilhado.rename(columns={"NOMEUP": "Bairro"})

dados_pizza = pd.DataFrame({
    "Bairro": ["Taquaril", "Santa Ines"],
    "IQVU": [0.568, 0.756]
})

dados_radar = dados_empilhado.rename(columns={"Valor": "Nota"}).copy()

st.title("Painel Prova - Numero de Veiculos")

with st.sidebar:
    st.header("Navegação")
    pagina = st.radio("Escolha uma seção", ["Tabela e filtros", "Questões 1 a 3"])
    bairros = st.multiselect(
        "Bairros exibidos", options=["Taquaril", "Santa Ines"],
        default=["Taquaril", "Santa Ines"]
    )
    anos = st.multiselect(
        "Anos exibidos", options=sorted(df_tabela["ANO"].unique().tolist()),
        default=sorted(df_tabela["ANO"].unique().tolist())
    )

df_visual = df_tabela[
    df_tabela["NOMEUP"].isin(bairros) & df_tabela["ANO"].isin(anos)
].copy()
df_visual_completo = df_filtrado[
    df_filtrado["NOMEUP"].isin(bairros) & df_filtrado["ANO"].isin(anos)
].copy()

if pagina == "Tabela e filtros":
    st.subheader("Tabela utilizada na resolução")
    st.dataframe(df_visual, use_container_width=True, hide_index=True)
    c1, c2, c3 = st.columns(3)
    c1.metric("Registros", len(df_visual))
    c2.metric("Bairros", df_visual["NOMEUP"].nunique())
    c3.metric("Média geral do IQVU", f'{df_visual["IQVU"].mean():.3f}' if not df_visual.empty else "—")
    st.info("O filtro remove os registros da NOVA SERIE e o bairro Centro, conforme o enunciado.")
else:
    st.header("Resolução — 3 gráficos do guia")
    st.markdown("Os gráficos abaixo usam **Plotly Express** e `st.plotly_chart()`, conforme solicitado.")

    # QUESTÃO 1 — Linha individual: Taquaril.
    st.subheader("1. Gráfico de Linha Individual — Taquaril")
    df_taquaril = df_visual[df_visual["NOMEUP"] == "Taquaril"]
    if not df_taquaril.empty:
        fig = px.line(df_taquaril, x="ANO", y="IQVU", markers=True,
                      title="Evolução do IQVU — Taquaril (1994 a 2016)",
                      template="plotly_dark")
        fig.update_traces(line_color=CORES_BAIRROS["Taquaril"], line_width=3, marker_size=8)
        fig.update_xaxes(type="category")  # Mantém somente os anos existentes.
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Selecione Taquaril e pelo menos um ano na barra lateral.")

    # QUESTÃO 2 — Linha individual: Santa Inês.
    st.subheader("2. Gráfico de Linha Individual — Santa Inês")
    df_santa = df_visual[df_visual["NOMEUP"] == "Santa Ines"]
    if not df_santa.empty:
        fig = px.line(df_santa, x="ANO", y="IQVU", markers=True,
                      title="Evolução do IQVU — Santa Inês (1994 a 2016)",
                      template="plotly_dark")
        fig.update_traces(line_color=CORES_BAIRROS["Santa Ines"], line_width=3, marker_size=8)
        fig.update_xaxes(type="category")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Selecione Santa Inês e pelo menos um ano na barra lateral.")
    # QUESTÃO 3 — Pizza com percentual, nome e valor.
    st.subheader("3. Gráfico de Pizza")
    dados_pizza_visual = dados_pizza[dados_pizza["Bairro"].isin(bairros)]
    fig = px.pie(dados_pizza_visual, names="Bairro", values="IQVU",
                 title="Proporção do IQVU entre os Bairros (2016)",
                 color="Bairro", color_discrete_map=CORES_BAIRROS,
                 template="plotly_dark")
    fig.update_traces(textinfo="percent+label+value")
    st.plotly_chart(fig, use_container_width=True)
st.markdown("---")
st.caption("Fonte indicada no modelo.py: dados abertos da Prefeitura de Belo Horizonte — https://dados.pbh.gov.br/")
