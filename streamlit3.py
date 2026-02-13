import streamlit as st
from streamlit_authenticator import Authenticate
import pandas as pd
from streamlit_option_menu import option_menu

st.title("connectez-vous pour voir mon site")

# Lecture du fichier CSV
df_users = pd.read_csv('users.csv')

# Conversion du DataFrame en dictionnaire au format requis
lesDonneesDesComptes = {'usernames': {}}

for index, row in df_users.iterrows():
    lesDonneesDesComptes['usernames'][row['name']] = {
        'name': row['name'],
        'password': row['password'],
        'email': row['email'],
        'failed_login_attemps': int(row['failed_login_attemps']),
        'logged_in': bool(row['logged_in']),
        'role': row['role']
    }

st.write("login : utilisateur ")
st.write("password: utilisateurMDP")

authenticator = Authenticate(
    lesDonneesDesComptes,
    "cookie name",
    "cookie key",
    30,
)

authenticator.login()

if st.session_state["authentication_status"]:
    # Sidebar avec message de bienvenue et déconnexion
    with st.sidebar:
        st.write(f"Bienvenue {st.session_state['name']}")
        authenticator.logout("Déconnexion")
    # Importation du module


    # Création du menu qui va afficher les choix qui se trouvent dans la variable options
        selection = option_menu(
            menu_title=None,
            options = ["Accueil", "Photos"]
        )
    # Menu de navigation dans la sidebar
    
    
    # Page Accueil
    if selection == "Accueil":
        st.title("Bienvenue sur ma page")
        st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExcXJ3aXJrZnU4Zjl4YzBqMzl3M2xlYnhsMmR4OHVsNWJ6Y3N2MWVybSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/3o7aCWJavAgtBzLWrS/giphy.gif")
    
    # Page Photos de chat
    elif selection == "Photos":
        st.title("Bienvenue dans l'album de mon chat 🐱")
        
        # Créer 3 colonnes pour afficher les images
        col1, col2, col3 = st.columns(3)
        
        # Images de chats (remplacez par vos propres images si vous le souhaitez)
        images_chat = [
            "https://cataas.com/cat?width=300&height=300",
            "https://cataas.com/cat?width=300&height=300&v=2",
            "https://cataas.com/cat?width=300&height=300&v=3"
        ]
        
        # Afficher les images en 3 colonnes
        for i, img_url in enumerate(images_chat):
            if i % 3 == 0:
                with col1:
                    st.image(img_url)
            elif i % 3 == 1:
                with col2:
                    st.image(img_url)
            else:
                with col3:
                    st.image(img_url)

elif st.session_state["authentication_status"] is False:
    st.error("L'username ou le password est/sont incorrect")
elif st.session_state["authentication_status"] is None:
    st.warning('Les champs username et mot de passe doivent être remplis')