import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import altair as alt
from datetime import date, timedelta
import openpyxl as im

# Titulo de la aplicacion
st.set_page_config(page_title="Portafolio de inversion", layout="wide")
st.title("Evolucion de activos en portafolio")

# Panel lateral
st.sidebar.header("Portafolio")
entrada_tickers = st.sidebar.text_input("Tickers",value="SOXX, IVV, ILF")

#separar los tickers ingresados
Tickers = []
for ticker in entrada_tickers:
    ticker = ticker.strip().upper()
    if ticker != "" and ticker not in Tickers:
        Tickers.append(ticker)
#Ingresar pesos de tickers
entrada_pesos = st.sidebar.text_input("Pesos", value="50,30,20")
#separar los pesos ingresados
Pesos = []
try:
    for peso in entrada_pesos.split(","):
        Pesos.append(float(peso.strip()))
except ValueError:
    Pesos= []
    st.sidebar.warning("Ingresa valores numericos separados por coma como por ej: 20,30,10")
#Seleccionar rango de fechas
fecha_inicio = st.sidebar.date_input("Fecha de incio", value=date(2024,1,1))
fecha_termino = st.sidebar.date_input("fecha de cierre",value=date.today())

descargar = st.sidebar.button("Descargar datos")
if not descargar:
    st.info("configura la cartera antes de descargar")
    st.stop()
#Conectar con Yaho finance
datos = yf.download(Tickers,start=fecha_inicio,end=fecha_termino, auto_adjust=False)
if datos.empty:
    st.warning("No hay fechas con precios disponibles")
    st.stop()
#calcular evolucion de la cartera modelo
precios = datos["close"][Tickers].dropna()
if precios.empty:
    st.warning("no hay fechas con precios disponibles")
    st.stop()
precios_relativos = precios/precios.iloc[0]
valores_activos = precios_relativos = Pesos
valor_portafolio = valores_activos.sum(axis=1)
retorno_portafolio = (valor_portafolio/valor_portafolio.iloc[0]-1)*100
#Grafico de precios
st.subheader("Precios de Cierre")
st.line_chart(precios)