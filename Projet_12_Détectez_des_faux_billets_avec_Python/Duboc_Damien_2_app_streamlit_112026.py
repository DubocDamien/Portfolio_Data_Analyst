import streamlit as st
import pandas as pd
import joblib

# Configuration de la page
st.set_page_config(
    page_title="ONCFM - Détection de Faux Billets",
    page_icon="Duboc_Damien_5_Logo_112026.png",
    layout="wide"
)


# 1. Fonction de prédiction
@st.cache_resource
def charger_modele(chemin_modele='Duboc_Damien_2_modele_billets_112026.pkl'):
    """Charge le modèle une seule fois en mémoire pour accélérer l'application."""
    return joblib.load(chemin_modele)

def predire_billets(df_entree, chemin_modele='Duboc_Damien_2_modele_billets_112026.pkl'):
    """
    Prédit si un ou plusieurs billets sont vrais ou faux à partir d'un DataFrame.
    """
    pipeline = charger_modele(chemin_modele)
    colonnes_attendues = list(pipeline.feature_names_in_)
    
    # Vérification que toutes les colonnes géométriques sont présentes
    colonnes_manquantes = [col for col in colonnes_attendues if col not in df_entree.columns]
    if colonnes_manquantes:
        raise ValueError(f"Colonnes manquantes dans le fichier : {colonnes_manquantes}")
        
    df = df_entree.copy()
    
    # Prédiction et calcul des probabilités
    X = df[colonnes_attendues]
    preds = pipeline.predict(X)
    probas = pipeline.predict_proba(X)
    
    # Formatage des résultats
    df['is_genuine_pred'] = preds
    df['Verdict'] = pd.Series(preds).map({
        True: '✅ Vrai billet', False: '🚨 Faux billet',
        1: '✅ Vrai billet', 0: '🚨 Faux billet'
    }).values
    df['Proba_Faux (%)'] = (probas[:, 0] * 100).round(2)
    df['Proba_Vrai (%)'] = (probas[:, 1] * 100).round(2)
    
    return df

# ==========================================
# 2. INTERFACE GRAPHIQUE STREAMLIT
# ==========================================

col_logo, col_titre = st.columns([1, 5], vertical_alignment="center")

with col_logo:
    st.image("Duboc_Damien_5_Logo_112026.png", width=1400)

with col_titre:
    st.title("Application de Détection de Faux Billets (ONCFM)")
    st.markdown(
        "Glissez-déposez un fichier CSV contenant les dimensions géométriques des billets "
        "(`diagonal`, `height_left`, `height_right`, `margin_low`, `margin_up`, `length`), "
        "puis cliquez sur le bouton pour lancer l'analyse."
    )

st.divider()

# Zone de glisser-déposer (Drag & Drop)
fichier_charge = st.file_uploader(
    "📂 Glissez et déposez votre fichier CSV ici",
    type=["csv"]
)

# Si un fichier a été glissé dans la zone
if fichier_charge is not None:
    try:
        # Lecture automatique du CSV (gère les virgules et les points-virgules)
        df_brut = pd.read_csv(fichier_charge, sep=None, engine='python')
        
        st.success(f"Fichier **{fichier_charge.name}** chargé avec succès ({len(df_brut)} billets détectés).")
        
        # Aperçu des données brutes chargées
        with st.expander("👁️ Voir un aperçu des données brutes du fichier", expanded=False):
            st.dataframe(df_brut, use_container_width=True)
            
        # Bouton pour lancer l'analyse
        if st.button("🔍 Lancer l'analyse des billets", type="primary"):
            with st.spinner("Analyse géométrique en cours..."):
                resultats = predire_billets(df_brut)
                
                # Calcul des compteurs pour le résumé
                nb_total = len(resultats)
                nb_vrais = int((resultats['is_genuine_pred'] == True).sum())
                nb_faux = int((resultats['is_genuine_pred'] == False).sum())
                
                st.subheader("📊 Résultats de l'analyse")
                
                # Affichage de 3 cartes de synthèse (KPI)
                col1, col2, col3 = st.columns(3)
                col1.metric("Total de billets analysés", nb_total)
                col2.metric("✅ Vrais billets", nb_vrais)
                col3.metric("🚨 Faux billets", nb_faux)
                
                # Mise en couleur des lignes selon le verdict (Vert = Vrai, Rouge = Faux)
                def colorier_verdict(val):
                    if 'Faux' in str(val):
                        return 'background-color: #ffebee; color: #b71c1c; font-weight: bold'
                    elif 'Vrai' in str(val):
                        return 'background-color: #e8f5e9; color: #1b5e20; font-weight: bold'
                    return ''

                # Sélection et ordre des colonnes à mettre en avant
                colonnes_affichage = [
                    col for col in ['id', 'Verdict', 'Proba_Vrai (%)', 'Proba_Faux (%)'] 
                    if col in resultats.columns
                ] + [
                    col for col in resultats.columns 
                    if col not in ['id', 'Verdict', 'Proba_Vrai (%)', 'Proba_Faux (%)', 'is_genuine_pred']
                ]
                
                st.dataframe(
                    resultats[colonnes_affichage].style.map(colorier_verdict, subset=['Verdict']),
                    use_container_width=True,
                    hide_index=True
                )
                
                # Bouton pour télécharger les résultats en CSV
                csv_export = resultats.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="📥 Télécharger les résultats complets (CSV)",
                    data=csv_export,
                    file_name=f"resultats_{fichier_charge.name}",
                    mime="text/csv"
                )
                
    except Exception as e:
        st.error(f"❌ Une erreur est survenue lors de l'analyse : {e}")