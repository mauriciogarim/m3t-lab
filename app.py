import panel as pn
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint
import pandas as pd

pn.extension()

# -------------------------
# TÍTULO
# -------------------------
title = pn.pane.Markdown("""
# 🚀 M3T Lab  
### Modeling, Measurement & Mathematical Analysis of Transport Systems
""")

# -------------------------
# MODO
# -------------------------
mode = pn.widgets.RadioButtonGroup(
    name='Mode',
    options=['Simulation', 'Synthetic Data', 'Comparison']
)

# -------------------------
# PARÂMETROS
# -------------------------
Q = pn.widgets.FloatSlider(name='Q', start=0.1, end=5, value=1)
V = pn.widgets.FloatSlider(name='V', start=0.5, end=10, value=1)
Cin = pn.widgets.FloatSlider(name='C_in', start=0, end=2, value=1)
C0 = pn.widgets.FloatSlider(name='C(0)', start=0, end=2, value=0)

noise = pn.widgets.FloatSlider(name='Noise', start=0, end=0.2, value=0.05)

file_input = pn.widgets.FileInput(accept='.csv')

# -------------------------
# MODELO
# -------------------------
def simulate():
    t = np.linspace(0, 10, 200)

    def model(C, t):
        return (Q.value/V.value)*(Cin.value - C)

    C = odeint(model, C0.value, t)
    return t, C.flatten()

# -------------------------
# PLOT
# -------------------------
def plot():
    t, C = simulate()

    fig, ax = plt.subplots()

    # Modelo
    if mode.value in ['Simulation', 'Comparison']:
        ax.plot(t, C, label='Model')

    # Dados sintéticos
    if mode.value in ['Synthetic Data', 'Comparison']:
        t_exp = np.linspace(0, 10, 30)
        C_exp = np.interp(t_exp, t, C)
        C_exp = C_exp + noise.value*np.random.randn(len(C_exp))
        ax.scatter(t_exp, C_exp, label='Synthetic Data')

    # Dados reais
    if file_input.value is not None:
        df = pd.read_csv(file_input.file)
        ax.scatter(df.iloc[:,0], df.iloc[:,1], label='Experimental Data')

    ax.set_xlabel("Time")
    ax.set_ylabel("Concentration")
    ax.set_title("Model vs Data Comparison")
    ax.legend()
    ax.grid()

    return fig

# -------------------------
# LAYOUT
# -------------------------
app = pn.Column(
    title,
    "## Select Analysis Mode",
    mode,
    "## Model Parameters",
    Q, V, Cin, C0,
    "## Experimental Conditions",
    noise,
    file_input,
    pn.bind(plot)
)

app.servable()