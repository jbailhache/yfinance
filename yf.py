
import yfinance as yf
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
import math

cac40 = [
    "AC.PA",       # Accor
    "AI.PA",       # Air Liquide
    "AIR.PA",      # Airbus
    "MT.AS",       # ArcelorMittal
    "CS.PA",       # AXA
    "BNP.PA",      # BNP Paribas
    "EN.PA",       # Bouygues
    "BVI.PA",      # Bureau Veritas
    "CAP.PA",      # Capgemini
    "CA.PA",       # Carrefour
    "ACA.PA",      # Crédit Agricole
    "BN.PA",       # Danone
    "DSY.PA",      # Dassault Systèmes
    "FGR.PA",      # Eiffage
    "ENGI.PA",     # Engie
    "EL.PA",       # EssilorLuxottica
    "ERF.PA",      # Eurofins Scientific
    "ENX.PA",      # Euronext
    "RMS.PA",      # Hermès International
    "KER.PA",      # Kering
    "OR.PA",       # L'Oréal
    "LR.PA",       # Legrand
    "MC.PA",       # LVMH
    "ML.PA",       # Michelin
    "ORA.PA",      # Orange
    "RI.PA",       # Pernod Ricard
    "PUB.PA",      # Publicis Groupe
    "RNO.PA",      # Renault
    "SAF.PA",      # Safran
    "SGO.PA",      # Saint-Gobain
    "SAN.PA",      # Sanofi
    "SU.PA",       # Schneider Electric
    "GLE.PA",      # Société Générale
    "STLAP.PA",    # Stellantis
    "STMPA.PA",    # STMicroelectronics
    "HO.PA",       # Thales
    "TTE.PA",      # TotalEnergies
    "URW.PA",      # Unibail-Rodamco-Westfield
    "VIE.PA",      # Veolia
    "DG.PA"        # Vinci
]

cryptos = [
    "BTC-USD",       # Bitcoin
    "ETH-USD",       # Ethereum
    "USDT-USD",      # Tether (USD₮)
    "BNB-USD",       # BNB (Binance Coin)
    "XRP-USD",       # XRP (Ripple)
    "SOL-USD",       # Solana
    "USDC-USD",      # USD Coin
    "DOGE-USD",      # Dogecoin
    "ADA-USD",       # Cardano
    "TRX-USD",       # TRON
    "AVAX-USD",      # Avalanche
    "LINK-USD",      # Chainlink
    "TON11419-USD",  # Toncoin
    "SHIB-USD",      # Shiba Inu
    "DOT-USD",       # Polkadot
    "BCH-USD",       # Bitcoin Cash
    "LTC-USD",       # Litecoin
    "NEAR-USD",      # NEAR Protocol
    "UNI7083-USD",   # Uniswap
    "XLM-USD",       # Stellar Lumens
    "ETC-USD",       # Ethereum Classic
    "ATOM-USD",      # Cosmos (ATOM)
    "ICP-USD",       # Internet Computer
    "FIL-USD",       # Filecoin
    "APT21794-USD",  # Aptos
    "ARB-USD",       # Arbitrum
    "OP-USD",        # Optimism
    "INJ-USD",       # Injective
    "AAVE-USD",      # Aave
    "SUI20947-USD"   # Sui
]

def exemple_mm():
    # Télécharger les données Airbus
    ticker = yf.Ticker("AIR.PA")
    data = ticker.history(period="1y")
    
    if data.empty:
        print("Aucune donnée disponible")
        exit()
    
    # Calcul des moyennes mobiles
    data["MM20"] = data["Close"].rolling(20).mean()
    data["MM50"] = data["Close"].rolling(50).mean()
        
    # Création du graphique
    fig = go.Figure()
    
    # Cours de clôture
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Close"],
        name="Airbus",
        line=dict(width=2)
    ))
    
    # Moyenne mobile 20 jours
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["MM20"],
        name="MM20",
        line=dict(width=1, dash="dot")
    ))
    
    # Moyenne mobile 50 jours
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["MM50"],
        name="MM50",
        line=dict(width=1, dash="dash")
    ))
    
    # Configuration du graphique
    fig.update_layout(
        title="Airbus (AIR.PA) - Historique boursier",
        xaxis_title="Date",
        yaxis_title="Cours (€)",
        template="plotly_white",
        hovermode="x unified",
        height=700,
        xaxis=dict(
            rangeslider=dict(visible=True),
            rangeselector=dict(
                buttons=[
                    dict(count=1, label="1 mois", step="month",
                         stepmode="backward"),
                    dict(count=3, label="3 mois", step="month",
                         stepmode="backward"),
                    dict(count=6, label="6 mois", step="month",
                         stepmode="backward"),
                    dict(count=1, label="1 an", step="year",
                         stepmode="backward"),
                    dict(step="all", label="Tout")
                ]
            )
        )
    )
    
    # Affichage dans le navigateur
    fig.show()
   
def exemple_ema():

    # Récupération des cours sur 2 ans
    ticker = yf.Ticker("AIR.PA")
    data = ticker.history(period="2y")
    
    # Calcul des moyennes mobiles exponentielles
    data["EMA9"] = data["Close"].ewm(span=9, adjust=False).mean()
    data["EMA20"] = data["Close"].ewm(span=20, adjust=False).mean()
    data["EMA50"] = data["Close"].ewm(span=50, adjust=False).mean()
    data["EMA200"] = data["Close"].ewm(span=200, adjust=False).mean()
    
    # Création du graphique
    fig = go.Figure()
    
    # Cours de clôture
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Close"],
        mode="lines",
        name="Cours Airbus",
        line=dict(color="black", width=2)
    ))
    
    # EMA 9
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["EMA9"],
        mode="lines",
        name="EMA 9",
        line=dict(color="blue", width=1.5)
    ))
    
    # EMA 20
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["EMA20"],
        mode="lines",
        name="EMA 20",
        line=dict(color="orange", width=1.5)
    ))
    
    # EMA 50
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["EMA50"],
        mode="lines",
        name="EMA 50",
        line=dict(color="green", width=1.5)
    ))
    
    # EMA 200
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["EMA200"],
        mode="lines",
        name="EMA 200",
        line=dict(color="red", width=1.5)
    ))
    
    # Mise en forme
    fig.update_layout(
        title="Airbus - Cours et moyennes mobiles exponentielles",
        xaxis_title="Date",
        yaxis_title="Cours (€)",
        template="plotly_white",
        hovermode="x unified",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0
        )
    )
    
    fig.show()


def exemple_mm_ema():
    
    # Téléchargement des données
    ticker = yf.Ticker("AIR.PA")
    data = ticker.history(period="2y")
    
    # Périodes des moyennes mobiles
    periodes = [20, 50, 200]
    
    # Calcul des SMA et EMA
    for p in periodes:
        data[f"SMA{p}"] = data["Close"].rolling(window=p).mean()
        data[f"EMA{p}"] = data["Close"].ewm(
            span=p, adjust=False
        ).mean()
    
    # Création du graphique
    fig = go.Figure()
    
    # Cours de clôture
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Close"],
        name="Cours Airbus",
        line=dict(color="black", width=2)
    ))
    
    # Moyennes mobiles simples (SMA)
    for p in periodes:
        fig.add_trace(go.Scatter(
            x=data.index,
            y=data[f"SMA{p}"],
            name=f"SMA {p}",
            line=dict(width=1.5, dash="solid")
        ))
    
    # Moyennes mobiles exponentielles (EMA)
    for p in periodes:
        fig.add_trace(go.Scatter(
            x=data.index,
            y=data[f"EMA{p}"],
            name=f"EMA {p}",
            line=dict(width=1.5, dash="dash")
        ))
    
    # Mise en forme
    fig.update_layout(
        title="Airbus - Cours, SMA et EMA",
        xaxis_title="Date",
        yaxis_title="Cours (€)",
        template="plotly_white",
        hovermode="x unified",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0
        )
    )
    
    fig.show()


def exemple_intraday_ohlc():

    # Récupération des cours intraday
    ticker = yf.Ticker("AIR.PA")
    
    data = ticker.history(
        period="1d",
        interval="5m"
    )
    
    # Calcul des moyennes mobiles exponentielles
    data["EMA9"] = data["Close"].ewm(
        span=9, adjust=False
    ).mean()
    
    data["EMA20"] = data["Close"].ewm(
        span=20, adjust=False
    ).mean()
    
    # Création du graphique
    fig = go.Figure()
    
    # Graphique OHLC
    fig.add_trace(go.Ohlc(
        x=data.index,
        open=data["Open"],
        high=data["High"],
        low=data["Low"],
        close=data["Close"],
        name="Airbus",
        increasing_line_color="green",
        decreasing_line_color="red"
    ))
    
    # EMA 9
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["EMA9"],
        mode="lines",
        name="EMA 9",
        line=dict(color="blue", width=1.5)
    ))
    
    # EMA 20
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["EMA20"],
        mode="lines",
        name="EMA 20",
        line=dict(color="orange", width=1.5)
    ))
    
    # Configuration
    fig.update_layout(
        title="Airbus - Graphique intraday OHLC avec EMA",
        xaxis_title="Date / Heure",
        yaxis_title="Cours (€)",
        template="plotly_white",
        xaxis_rangeslider_visible=False,
        hovermode="x unified",
        height=750
    )
    
    fig.show()
        
        
def exemple_intraday():

    # Récupération des cours intraday
    ticker = yf.Ticker("AIR.PA")
    
    data = ticker.history(
        period="1d",
        interval="1m"
    )
    
    # Calcul des moyennes mobiles exponentielles
    data["EMA9"] = data["Close"].ewm(
        span=9, adjust=False
    ).mean()
    
    data["EMA20"] = data["Close"].ewm(
        span=20, adjust=False
    ).mean()
    
    # Création du graphique
    fig = go.Figure()
    
    # Graphique Clôture
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Close"],
        name="Airbus",
        line=dict(color="black", width=1.5)
    ))
    
    # EMA 9
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["EMA9"],
        mode="lines",
        name="EMA 9",
        line=dict(color="blue", width=1.5)
    ))
    
    # EMA 20
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["EMA20"],
        mode="lines",
        name="EMA 20",
        line=dict(color="orange", width=1.5)
    ))
    
    # Configuration
    fig.update_layout(
        title="Airbus - Graphique intraday Clôture avec EMA",
        xaxis_title="Date / Heure",
        yaxis_title="Cours (€)",
        template="plotly_white",
        xaxis_rangeslider_visible=False,
        hovermode="x unified",
        height=750
    )
    
    fig.show()
    

def calcul_ema(prix, periode): 
    alpha = 2 / (periode + 1)
    ema = []
    # Initialisation : première EMA = premier cours
    ema_precedente = prix.iloc[0]
    for cours in prix:
        ema_actuelle = (
            alpha * cours
            + (1 - alpha) * ema_precedente
        )
        ema.append(ema_actuelle)
        ema_precedente = ema_actuelle
    return pd.Series(ema, index=prix.index)
        
    
def exemple_ema_perso():

    # Récupération des cours journaliers
    data = yf.Ticker("AIR.PA").history(period="1y")
        
    # Calcul des EMA
    data["EMA9"] = calcul_ema(data["Close"], 9)
    data["EMA20"] = calcul_ema(data["Close"], 20)
    data["EMA50"] = calcul_ema(data["Close"], 50)
    data["EMA200"] = calcul_ema(data["Close"], 200)
    
    # Graphique
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Close"],
        name="Cours Airbus",
        line=dict(color="black")
    ))
    
    for periode in [9, 20, 50, 200]:
    
        fig.add_trace(go.Scatter(
            x=data.index,
            y=data[f"EMA{periode}"],
            name=f"EMA {periode}"
        ))
    
    fig.update_layout(
        title="Airbus - EMA calculées manuellement",
        template="plotly_white",
        hovermode="x unified",
        yaxis_title="Cours (€)"
    )
    
    fig.show()
       
            
def f(cours):
    return [
        cours * 2,
        cours / 2,
        cours + 10,
        cours - 10
    ]
    
def calcul_indicateurs(prix):
    indicateurs = None
    for cours in prix:
        newind = f(cours)
        if indicateurs is None:
            indicateurs = [[] for _ in newind]
        for i, valeur in enumerate(newind):
            indicateurs[i].append(valeur)
    return pd.DataFrame(
        {f"Indicateur{i+1}": ind for i, ind in enumerate(indicateurs)},
        index=prix.index
    )       
                   

def exemple_indicateurs():
    # Récupération des cours Airbus sur un an
    data = yf.Ticker("AIR.PA").history(period="1y")
    # Calcul de tous les indicateurs
    resultats = calcul_indicateurs(data["Close"])    
    # Ajout de toutes les colonnes au DataFrame initial
    data = pd.concat([data, resultats], axis=1)    
    # print(data.tail())                   
    	
    fig = go.Figure()    
    # Cours de clôture
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Close"],
        name="Cours Airbus"
    ))    
    # Ajout automatique de tous les indicateurs
    for colonne in resultats.columns:    
        fig.add_trace(go.Scatter(
            x=resultats.index,
            y=resultats[colonne],
            name=colonne
        ))    
    fig.update_layout(
        title="Airbus - Cours et indicateurs",
        template="plotly_white",
        hovermode="x unified"
    )    
    fig.show()
    
    
def calcul_mme(p, cours, newind):
    # p = 20
    a = 2.0 / (p + 1)
    if newind is None:
        return [
            cours
        ]
    else:
        return [
            a * cours + (1-a) * newind[0]
        ]
    
def calcul_indicateurs_mme(p, prix):
    indicateurs = None
    newind = None
    for cours in prix:
        newind = calcul_mme(p, cours, newind)
        if indicateurs is None:
            indicateurs = [[] for _ in newind]
        for i, valeur in enumerate(newind):
            indicateurs[i].append(valeur)
    return pd.DataFrame(
        {f"Indicateur{i+1}": ind for i, ind in enumerate(indicateurs)},
        index=prix.index
    )       
                   
def exemple_indicateurs_mme():
    # Récupération des cours Airbus sur un an
    data = yf.Ticker("AIR.PA").history(period="1y")
    # Calcul de tous les indicateurs
    resultats = calcul_indicateurs_mme(20, data["Close"])    
    # Ajout de toutes les colonnes au DataFrame initial
    data = pd.concat([data, resultats], axis=1)    
    # print(data.tail())                   
    	
    fig = go.Figure()    
    # Cours de clôture
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Close"],
        name="Cours Airbus"
    ))    
    # Ajout automatique de tous les indicateurs
    for colonne in resultats.columns:    
        fig.add_trace(go.Scatter(
            x=resultats.index,
            y=resultats[colonne],
            name=colonne
        ))    
    fig.update_layout(
        title="Airbus - Cours et indicateurs",
        template="plotly_white",
        hovermode="x unified"
    )    
    fig.show()    
    

def calcul_mme_numpy(p, newind, cours):
    # p = 20
    a = 2.0 / (p + 1)
    if newind is None:
        return np.array([
            cours
        ])
    else:
        return np.array([
            a * cours + (1-a) * newind[0]
        ])
    
def calcul_indicateurs_mme_numpy(p, prix):
    indicateurs = None
    newind = None
    for cours in prix:
        newind = calcul_mme_numpy(p, newind, cours)
        if indicateurs is None:
            indicateurs = [[] for _ in newind]
        for i, valeur in enumerate(newind):
            indicateurs[i].append(valeur)
    return pd.DataFrame(
        {f"Indicateur{i+1}": ind for i, ind in enumerate(indicateurs)},
        index=prix.index
    )       
                   
def exemple_indicateurs_mme_numpy():
    # Récupération des cours Airbus sur un an
    data = yf.Ticker("AIR.PA").history(period="1y")
    # Calcul de tous les indicateurs
    resultats = calcul_indicateurs_mme_numpy(20, data["Close"])    
    # Ajout de toutes les colonnes au DataFrame initial
    data = pd.concat([data, resultats], axis=1)    
    # print(data.tail())                   
    	
    fig = go.Figure()    
    # Cours de clôture
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Close"],
        name="Cours Airbus"
    ))    
    # Ajout automatique de tous les indicateurs
    for colonne in resultats.columns:    
        fig.add_trace(go.Scatter(
            x=resultats.index,
            y=resultats[colonne],
            name=colonne
        ))    
    fig.update_layout(
        title="Airbus - Cours et indicateurs",
        template="plotly_white",
        hovermode="x unified"
    )    
    fig.show()    
          
def mtmme(p):
    a = 2.0 / (p + 1.0)
    return np.array([1.0-a, a])          
          
def calcul_numpy(mt, newind, cours):
    # p = 20
    if newind is None:
        return np.array([
            cours
        ])
    else:
        return mt @ np.hstack((newind, [cours])).reshape(-1,1)        
    
def calcul_indicateurs_numpy(p, prix):
    indicateurs = None
    newind = None
    for cours in prix:
        newind = calcul_numpy(p, newind, cours)
        if indicateurs is None:
            indicateurs = [[] for _ in newind]
        for i, valeur in enumerate(newind):
            indicateurs[i].append(valeur)
    return pd.DataFrame(
        {f"Indicateur{i+1}": ind for i, ind in enumerate(indicateurs)},
        index=prix.index
    )       
                   
def exemple_indicateurs_numpy():
    # Récupération des cours Airbus sur un an
    data = yf.Ticker("AIR.PA").history(period="1y")
    # Calcul de tous les indicateurs
    mt = mtmme(20)
    resultats = calcul_indicateurs_numpy(mt, data["Close"])    
    # Ajout de toutes les colonnes au DataFrame initial
    data = pd.concat([data, resultats], axis=1)    
    # print(data.tail())                   
    	
    fig = go.Figure()    
    # Cours de clôture
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Close"],
        name="Cours Airbus"
    ))    
    # Ajout automatique de tous les indicateurs
    for colonne in resultats.columns:    
        fig.add_trace(go.Scatter(
            x=resultats.index,
            y=resultats[colonne],
            name=colonne
        ))    
    fig.update_layout(
        title="Airbus - Cours et indicateurs",
        template="plotly_white",
        hovermode="x unified"
    )    
    fig.show()    


def mtmmesm(p):
    a = 2.0 / (p + 1.0)
    return np.array([[0.0, a-1.0, 1.0-a], [0.0, 1.0-a, a]])          
          
def calcul_numpy_sm(mt, newind, cours):
    # p = 20
    if newind is None:
        return np.array([0.0, cours])
    else:
        return mt @ np.hstack((newind, [cours])).reshape(-1,1).flatten()        
    
def calcul_indicateurs_numpy_sm(mt, prix):
    indicateurs = None
    newind = None
    for cours in prix:
        newind = calcul_numpy_sm(mt, newind, cours)
        if indicateurs is None:
            indicateurs = [[] for _ in newind]
        for i, valeur in enumerate(newind):
            indicateurs[i].append(valeur)
    return pd.DataFrame(
        {f"Indicateur{i+1}": ind for i, ind in enumerate(indicateurs)},
        index=prix.index
    )       
                   
def exemple_indicateurs_numpy_sm():
    # Récupération des cours Airbus sur un an
    data = yf.Ticker("AIR.PA").history(period="1y")
    # Calcul de tous les indicateurs
    mt = mtmmesm(20)
    resultats = calcul_indicateurs_numpy_sm(mt, data["Close"])    
    # Ajout de toutes les colonnes au DataFrame initial
    data = pd.concat([data, resultats], axis=1)    
    # print(data.tail())                   
    	
    fig = go.Figure()    
    # Cours de clôture
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Close"],
        name="Cours Airbus"
    ))    
    # Ajout automatique de tous les indicateurs
    for colonne in resultats.columns:    
        fig.add_trace(go.Scatter(
            x=resultats.index,
            y=resultats[colonne],
            name=colonne
        ))    
    fig.update_layout(
        title="Airbus - Cours et indicateurs",
        template="plotly_white",
        hovermode="x unified"
    )    
    fig.show()    
        

def mt_mme_sm_ohlc(p):
    a = 2.0 / (p + 1.0)
    return np.array([[0.0, a-1.0, 0.0, 0.0, 0.0, 1.0-a], 
                     [0.0, 1.0-a, 0.0, 0.0, 0.0, a]])          
          
def calcul_numpy_sm_ohlc(mt, newind, ohlc):
    # p = 20
    if newind is None:
        # initial value
        return np.array([0.0, ohlc[3]])
    else:
        # next value
        return mt @ np.hstack((newind, ohlc)).reshape(-1,1).flatten()        
    
def calcul_indicateurs_numpy_sm_ohlc(mt, data):
    indicateurs = None
    newind = None
    for date, row in data.iterrows():
        ohlc = row[["Open", "High", "Low", "Close"]].to_list()
        newind = calcul_numpy_sm_ohlc(mt, newind, ohlc)
        if indicateurs is None:
            indicateurs = [[] for _ in newind]
        for i, valeur in enumerate(newind):
            indicateurs[i].append(valeur)
    return pd.DataFrame(
        {f"Indicateur{i+1}": ind for i, ind in enumerate(indicateurs)},
        index=data.index
    )       
                   
def exemple_indicateurs_numpy_sm_ohlc():
    # Récupération des cours Airbus sur un an
    data = yf.Ticker("AIR.PA").history(period="1y")
    # Calcul de tous les indicateurs
    mt = mt_mme_sm_ohlc(20)
    resultats = calcul_indicateurs_numpy_sm_ohlc(mt, data)    
    # Ajout de toutes les colonnes au DataFrame initial
    data = pd.concat([data, resultats], axis=1)    
    # print(data.tail())                   
    	
    fig = go.Figure()    
    # Cours de clôture
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Close"],
        name="Cours Airbus"
    ))    
    # Ajout automatique de tous les indicateurs
    for colonne in resultats.columns:    
        fig.add_trace(go.Scatter(
            x=resultats.index,
            y=resultats[colonne],
            name=colonne
        ))    
    fig.update_layout(
        title="Airbus - Cours et indicateurs",
        template="plotly_white",
        hovermode="x unified"
    )    
    fig.show()    
        
        
def mt_mme_sm_ohlc_log(p):
    a = 2.0 / (p + 1.0)
    return np.array([[0.0, a-1.0, 0.0, 0.0, 0.0, 1.0-a], 
                     [0.0, 1.0-a, 0.0, 0.0, 0.0, a]])          
          
def calcul_numpy_sm_ohlc_log(mt, newind, ohlc):
    # p = 20
    if newind is None:
        # initial value
        return np.array([0.0, ohlc[3]])
    else:
        # next value
        return mt @ np.hstack((newind, ohlc)).reshape(-1,1).flatten()        
    
def calcul_indicateurs_numpy_sm_ohlc_log(mt, data):
    indicateurs = None
    newind = None
    for date, row in data.iterrows():
        ohlc = row[["Open", "High", "Low", "Close"]].to_list()
        ohlc_log = [np.log(cours) for cours in ohlc]
        newind = calcul_numpy_sm_ohlc_log(mt, newind, ohlc_log)
        if indicateurs is None:
            indicateurs = [[] for _ in newind]
        for i, valeur in enumerate(newind):
            indicateurs[i].append(valeur)
    return pd.DataFrame(
        {f"Indicateur{i+1}": ind for i, ind in enumerate(indicateurs)},
        index=data.index
    )       
                   
def exemple_indicateurs_numpy_sm_ohlc_log():
    # Récupération des cours Airbus sur un an
    data = yf.Ticker("AIR.PA").history(period="1y")
    # Calcul de tous les indicateurs
    mt = mt_mme_sm_ohlc_log(20)
    resultats = calcul_indicateurs_numpy_sm_ohlc_log(mt, data)    
    # Ajout de toutes les colonnes au DataFrame initial
    data = pd.concat([data, resultats], axis=1)    
    # print(data.tail())                   
    	
    fig = go.Figure()    
    # Cours de clôture
    fig.add_trace(go.Scatter(
        x=data.index,
        y=np.log(data["Close"]),
        name="Cours Airbus"
    ))    
    # Ajout automatique de tous les indicateurs
    for colonne in resultats.columns:   
      if colonne != "Indicateur1": 
        fig.add_trace(go.Scatter(
            x=resultats.index,
            y=resultats[colonne],
            name=colonne
        ))    
    fig.update_layout(
        title="Airbus - Cours et indicateurs",
        template="plotly_white",
        hovermode="x unified"
    )    
    fig.show()

       
def mt_mme_sm_ohlc_log_trade(p):
    a = 2.0 / (p + 1.0)
    return np.array([[0.0, a-1.0, 0.0, 0.0, 0.0, 1.0-a], 
                     [0.0, 1.0-a, 0.0, 0.0, 0.0, a]])          
          
def calcul_numpy_sm_ohlc_log_trade(mt, newind, ohlc):
    # p = 20
    if newind is None:
        # initial value
        return np.array([0.0, ohlc[3]])
    else:
        # next value
        return mt @ np.hstack((newind, ohlc)).reshape(-1,1).flatten()        
    
def calcul_indicateurs_numpy_sm_ohlc_log_trade(mt, data):
    indicateurs = None
    newind = None
    k = 10000.0
    bfees = 5.0
    bfees_rate = 0.001
    ttf = 0.004
    sfees = 5.0
    sfees_rate = 0.001
    n = 0
    dates = []
    actions_detenues = []
    valeur_portefeuille = []
    for date, row in data.iterrows():
      ohlc = row[["Open", "High", "Low", "Close"]].to_list()
      if not np.isnan(ohlc[3]):
        ohlc_log = [np.log(cours) for cours in ohlc]
        newind = calcul_numpy_sm_ohlc_log_trade(mt, newind, ohlc_log)
        if newind[0] >= 0.01: 
            # buy            
            b = int((k - bfees) / (ohlc[3] * (1 + bfees_rate + ttf)))
            if (b > 0.0):
                n = n + b
                k = k - bfees - b * ohlc[3] * (1 + ttf + bfees_rate)
        elif newind[0] <= -0.04:
            # sell
            if n > 0:
                k = k - sfees + n * ohlc[3] * (1 - sfees_rate)
                n = 0            
        print(f"k={k:.2f} n={n} total:{k+n*ohlc[3]:.2f}")
        dates.append(date)
        actions_detenues.append(n)
        valeur_portefeuille.append(k + n * ohlc[3])
        if indicateurs is None:
            indicateurs = [[] for _ in newind]
        for i, valeur in enumerate(newind):
            indicateurs[i].append(valeur)
    result = pd.DataFrame(
        {f"Indicateur{i+1}": ind for i, ind in enumerate(indicateurs)},
        index=dates
    )       
    result["Actions détenues"] = actions_detenues
    result["Valeur portefeuille"] = valeur_portefeuille
    return result
                   
def exemple_indicateurs_numpy_sm_ohlc_log_trade_1():
    # Récupération des cours Airbus sur un an
    data = yf.Ticker("AIR.PA").history(period="1y")
    # Calcul de tous les indicateurs
    mt = mt_mme_sm_ohlc_log_trade(20)
    resultats = calcul_indicateurs_numpy_sm_ohlc_log_trade(mt, data)    
    # Ajout de toutes les colonnes au DataFrame initial
    data = pd.concat([data, resultats], axis=1)    
    # print(data.tail())                   
    	
    fig = go.Figure()    
    # Cours de clôture
    fig.add_trace(go.Scatter(
        x=data.index,
        y=np.log(data["Close"]),
        name="Cours Airbus"
    ))    
    # Ajout automatique de tous les indicateurs
    for colonne in resultats.columns:   
      if colonne != "Indicateur1": 
        fig.add_trace(go.Scatter(
            x=resultats.index,
            y=resultats[colonne],
            name=colonne
        ))    
    fig.update_layout(
        title="Airbus - Cours et indicateurs",
        template="plotly_white",
        hovermode="x unified"
    )    
    fig.show()
    

def exemple_indicateurs_numpy_sm_ohlc_log_trade():
    # Récupération des cours Airbus sur un an
    data = yf.Ticker("AIR.PA").history(period="1y")
    # Calcul de tous les indicateurs
    mt = mt_mme_sm_ohlc_log_trade(20)
    resultats = calcul_indicateurs_numpy_sm_ohlc_log_trade(mt, data)    
    # Ajout de toutes les colonnes au DataFrame initial
    data = pd.concat([data, resultats], axis=1)    
    # print(data.tail())                   
    	
    fig = make_subplots(
        rows=3,
        cols=1,
        shared_xaxes=True,
        vertical_spacing=0.06,
        row_heights=[0.5, 0.25, 0.25],
        subplot_titles=(
            "Cours Airbus et indicateurs",
            "Nombre d'actions détenues",
            "Valeur totale du portefeuille"
        )
    )
    
    # Graphique supérieur : cours de clôture
    fig.add_trace(go.Scatter(
        x=data.index,
        y=np.log(data["Close"]),
        name="Log(Close)"
    ), row=1, col=1)
    
    # Graphique supérieur : indicateurs sauf Indicateur1
    for colonne in resultats.columns:
        if colonne != "Indicateur1" and colonne != "Actions détenues" and colonne != "Valeur portefeuille":
            fig.add_trace(go.Scatter(
                x=resultats.index,
                y=resultats[colonne],
                name=colonne
            ), row=1, col=1)
    
    # Graphique inférieur : nombre d'actions détenues
    fig.add_trace(go.Scatter(
        x=resultats.index,
        y=resultats["Actions détenues"],
        name="Actions détenues",
        mode="lines",
        line_shape="hv"
    ), row=2, col=1)
    
    # Troisième graphique : valeur totale du portefeuille
    fig.add_trace(go.Scatter(
        x=resultats.index,
        y=resultats["Valeur portefeuille"],
        name="Valeur portefeuille",
        mode="lines"
    ), row=3, col=1)

    # Mise en forme
    fig.update_layout(
        title="Airbus - Cours, indicateurs et portefeuille",
        template="plotly_white",
        hovermode="x unified",
        height=800
    )
    
    fig.update_yaxes(title_text="Logarithme du cours", row=1, col=1)
    fig.update_yaxes(title_text="Nombre d'actions", row=2, col=1)
    fig.update_yaxes(title_text="Capital (€)", row=3, col=1)
    
    fig.update_xaxes(title_text="Date", row=3, col=1)
    
    fig.show()    	
    
        
                                    
