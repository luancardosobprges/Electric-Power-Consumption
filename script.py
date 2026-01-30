import pandas as pd
import plotly.express as px
import streamlit as st


# Definições dos gráficos ------------------------------------------------------------ #

# Paleta de cores para as submedições
cores_subs = {
    'sub1_wh': "#57A0C4",
    'sub2_wh': "#90F7C2",
    'sub3_wh': "#FAA6C0"
}

# Paleta de cores para análise de sazonalidade
cores_estacoes = {
    'winter': "#895294",
    'spring': "#FF5A7D",
    'summer': "#FF9A7A",
    'fall':   "#FFD98E"
}

ordem_estacoes = ['winter', 'spring', 'summer', 'fall']
# ------------------------------------------------------------------------------------ #


# # Mapeamentos ---------------------------------------------------------------------- #

# Mapeamento de meses numéricos para nomes em português
mapa_meses = {
    1: 'Janeiro',
    2: 'Fevereiro',
    3: 'Março',
    4: 'Abril',
    5: 'Maio',
    6: 'Junho',
    7: 'Julho',
    8: 'Agosto',
    9: 'Setembro',
    10: 'Outubro',
    11: 'Novembro',
    12: 'Dezembro'
}

# Classificação de meses em estações do ano em Paris (Onde foi coletado os dados)
mapa_estacoes = {
    1: 'winter',
    2: 'winter',
    3: 'winter',
    4: 'spring',
    5: 'spring',
    6: 'spring',
    7: 'summer',
    8: 'summer',
    9: 'summer',
    10: 'fall',
    11: 'fall',
    12: 'fall'
}
# ------------------------------------------------------------------------------------ #


# Leitura dos dados de consumo elétrico com tratamento de valores ausentes
df = pd.read_csv('household_power_consumption.txt', sep=';', na_values='?')

# Conversão da coluna de data para formato datetime
df['Data'] = pd.to_datetime(df['Data'], dayfirst=True)

# Ordenação cronológica para garantir consistência em séries temporais
df = df.sort_values(['Data', 'Hora'])

# Criação de timestamp completo (data + hora) para análises horárias
df['datetime'] = pd.to_datetime(
    df['Data'].astype(str) + ' ' + df['Hora'].astype(str)
)

# Criação de colunas com os nomes das estações e meses de cada dado
df['Station'] = df['Data'].dt.month.map(mapa_estacoes)
df['mes_nome'] = df['Data'].dt.month.map(mapa_meses)


# Sidebar ---------------------------------------------------------------------------- #
# Permitem análise temporal em diferentes níveis (dia, mês e ano)

day = st.sidebar.selectbox("Dia", df["Data"].dt.day.sort_values().unique())

month = st.sidebar.selectbox(
    "Mês",
    sorted(df["mes_nome"].unique(), key=lambda x: list(mapa_meses.values()).index(x))
)

year = st.sidebar.selectbox("Ano", df["Data"].dt.year.unique())
# ------------------------------------------------------------------------------------ #


# Grafico 1 - Consumo mensal por submedição ------------------------------------------ #

# Conversão de dados minuto a minuto para energia diária (Wh)
df_filtered_month = (
    df[
        (df["Data"].dt.year == year) &
        (df["mes_nome"] == month)
    ]
    .groupby("Data")[['sub1_wh', 'sub2_wh', 'sub3_wh']]
    .sum()
    .reset_index()
)


col1, col2 = st.columns(2)
col3, col4, col5 = st.columns(3)


fig_month = px.bar(
    df_filtered_month,
    x="Data",
    y=["sub1_wh", "sub2_wh", "sub3_wh"],
    title="Consumo mensal por submedição",
    barmode="group",
    labels={
        "Data": "Dia",
        "value": "Energia ativa (Wh)",
        "variable": "Submedição"
    },
    color_discrete_map=cores_subs
)

# Função que renomeia a legenda
fig_month.for_each_trace(lambda t: t.update(
    name={
        'sub1_wh': 'Cozinha',
        'sub2_wh': 'Lavanderia',
        'sub3_wh': 'Aquecedor / Ar-condicionado'
    }.get(t.name, t.name)
))

col1.plotly_chart(fig_month)
# ------------------------------------------------------------------------------------ #


# Grafico 2 - Consumo diário por medição --------------------------------------------- #

# Filtragem dos dados para observar padrões horários e picos de consumo
df_filtered_day = df[
    (df['datetime'].dt.year == year) &
    (df["mes_nome"] == month) &
    (df['datetime'].dt.day == day)
]


fig_day = px.line(
    df_filtered_day,
    x='datetime',
    y=['sub1_wh', 'sub2_wh', 'sub3_wh'],
    labels={
        'datetime': 'Hora',
        'value': 'Energia ativa (Wh)',
        'variable': 'Submedição'
    },
    title='Consumo diário por submedição',
    color_discrete_map=cores_subs
)

# Função que renomeia a legenda
fig_day.for_each_trace(lambda t: t.update(
    name={
        'sub1_wh': 'Cozinha',
        'sub2_wh': 'Lavanderia',
        'sub3_wh': 'Aquecedor / Ar-condicionado'
    }.get(t.name, t.name)
))

col2.plotly_chart(fig_day)
# ------------------------------------------------------------------------------------ #


# Gráfico 3, 4 e 5 - Consumo por estação do ano -------------------------------------- #

# Filtragem anual do consumo, observando a estações do ano
df_filtered_year = (
    df[
        (df["Data"].dt.year == year)
    ]
    .groupby(["Data",'Station'])[['sub1_wh', 'sub2_wh', 'sub3_wh']]
    .sum()
    .reset_index()
)

# Submedição 1
fig_sub1_station = px.pie(
    df_filtered_year,
    names='Station',
    values='sub1_wh',
    title='Cozinha',
    color='Station',
    color_discrete_map=cores_estacoes,
    category_orders={'Station': ordem_estacoes}
)

col3.plotly_chart(fig_sub1_station)

# Submedição 2
fig_sub2_station = px.pie(
    df_filtered_year,
    names='Station',
    values='sub2_wh',
    title='Lavanderia',
    color='Station',
    color_discrete_map=cores_estacoes,
    category_orders={'Station': ordem_estacoes}
)

col4.plotly_chart(fig_sub2_station)

# Submedição 3
fig_sub3_station = px.pie(
    df_filtered_year,
    names='Station',
    values='sub3_wh',
    title='Aquecedor/ Ar-condicionado',
    color='Station',
    color_discrete_map=cores_estacoes,
    category_orders={'Station': ordem_estacoes}
)

col5.plotly_chart(fig_sub3_station)
# ------------------------------------------------------------------------------------ #