import numpy as np
import streamlit as st
import pandas as pd

st.write(''' # Predicción de la temperatura en México''')
st.image("temperatura.png", caption="La temperatura")

st.header('Descripción de los datos')

def user_input_features():
  # Entradas del usuario
  Ciudad = st.number_input('Ciudad a elegir: Acapulco=1, Acuña= 2, Aguascalientes= 3', min_value=1, max_value=3, value = 1)
  Año = st.number_input('En que año:',  min_value=0, max_value=3000, value = 0)
  Mes = st.number_input('En que mes:',  min_value=1, max_value=12, value = 1)

#Utilizamos los nombres de nuestro conjunto de datos
  user_input_data = {'City': Ciudad,
                     'Year': Año,
                     'Month': Mes,
                     }

  features = pd.DataFrame(user_input_data, index=[0])

  return features

df = user_input_features()
datos =  pd.read_csv('temperaturas_mexico.csv', encoding='latin-1')
X = datos.drop(columns='AverageTemperature')
y = datos['AverageTemperature']

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=1613797)
LR = LinearRegression()
LR.fit(X_train,y_train)

b1 = LR.coef_
b0 = LR.intercept_
prediccion = b0 + b1[0]*df['City'] + b1[1]*df['Year'] + b1[2]*df['Month']

st.subheader('Cálculo de la Temperatura')
st.write('La temperatura en la ciudad dada con la fecha dada es de ', prediccion)
