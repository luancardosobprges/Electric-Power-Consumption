# Consumo de Energia Elétrica Doméstica

## Introdução
Este projeto consiste em um estudo de **análise de dados em Python**, utilizando as bibliotecas **Pandas**, **Plotly** e **Streamlit**.

O objetivo é analisar o **consumo energético residencial** de uma casa localizada na França, permitindo a visualização do consumo **mensal**, **diário** e **sazonal** ao longo de um período de **5 anos**.  
Os dados possuem resolução de **1 minuto** e contam com **três submedições** realizadas em diferentes pontos da residência.

O conjunto de dados foi obtido a partir do repositório da **UCI Machine Learning Repository**:  
🔗 https://archive.ics.uci.edu/dataset/235/individual+household+electric+power+consumption

---

## Funcionalidades
- Visualização do consumo mensal por submedição
- Análise do consumo diário e horários de pico
- Estudo de sazonalidade do consumo energético
- Dashboard interativo com filtros de **dia**, **mês** e **ano**

---

## Tecnologias utilizadas
- Python
- Pandas
- Plotly
- Streamlit

---

## Como utilizar

### 1️. Instalação das dependências
Execute os comandos abaixo no terminal:

```bash
pip install pandas
pip install plotly
pip install streamlit
```

### 2️. Execução da aplicação
Com as dependências instaladas, execute o arquivo principal do projeto:

```bash
streamlit run script.py
```