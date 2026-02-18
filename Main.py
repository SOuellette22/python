import streamlit as st

def main():
     
    home_page = st.Page("pages/Home.py", title = "Home", icon = "🏠")
    addition_page = st.Page("pages/Addition.py", title = "Matrix Addition", icon = "➕")
     
    pg = st.navigation([home_page, addition_page])
     
    pg.run()
         
    
if __name__ == "__main__":
    main()