import streamlit as st

def main():
    st.title("Linear Algebra App")
    st.write("Welcome to the Linear Algebra App! This app provides various tools and resources for learning and practicing linear algebra concepts.")
    
    st.header("Features")
    st.write("- Matrix Operations: Perform matrix addition, subtraction, multiplication, and more.")
    st.write("- Vector Operations: Calculate dot products, cross products, and vector norms.")
    st.write("- Eigenvalues and Eigenvectors: Compute eigenvalues and eigenvectors of matrices.")
    st.write("- Linear Transformations: Visualize linear transformations in 2D and 3D.")
    
    st.header("Get Started")
    st.write("To get started, select a feature from the sidebar and follow the instructions provided.")

if __name__ == "__main__":
    main()