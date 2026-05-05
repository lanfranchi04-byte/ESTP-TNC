import streamlit as st
import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import time 

st.write("Hello, streamlit !")

st.title("TP ESTP jour 5 découverte de streamlit")
st.subheader("Liste des fonctionnalités de Streamlit")
st.markdown("This is a markdown text. You can use **bold** and *italic* text, as well as [links](https://www.streamlit.io/).")

st.sidebar.header("options")
nom = st.sidebar.text_input("Entrez votre nom")
if nom:
    st.sidebar.success(f"Bonjour, {nom} !")

# choix dans une liste déroulante 
graphique = st.sidebar.selectbox("Type de graphique", ["ligne", "barres", "aucun"])

# chargement de fichier 
uploaded_file = st.file_uploader("Choisissez un fichier CSV", type="csv")
if uploaded_file is not None:
    st.write("Fichier chargé avec succès !")
    df = pd.read_csv(uploaded_file) # lecture du fichier CSV par pandas 
    st.dataframe(df.head())  # affichage du dataframe dans streamlit

    if graphique != "aucun":
        if graphique == "ligne":
            st.line_chart(df)
        elif graphique == "barres":
            st.bar_chart(df)    

# slider pour sélectionner une valeur 
age = st.slider("Sélectionnez votre âge", 0, 100, 5)
st.write(f"Votre âge est : {age}")

# checkbox
if st.checkbox("Afficher un message secret"):
    st.write("Voici le message secret : Streamlit est génial !")    

# spinner pour simuler une tâche en cours
if st.button("Lancer une tâche longue"):
    with st.spinner("Traitement en cours..."):
        time.sleep(5)  # simuler une tâche longue
    st.success("Tâche terminée !")