import numpy as np
import streamlit as st

def main():
    st.title("Linear Algebra Matrix Addition")
    
    st.write("Enter two matrices to perform addition. The matrices must have the same dimensions.")
    
    # Input for Matrix A
    st.subheader("Matrix A")
    rows_a = st.number_input("Number of rows in Matrix A", min_value=1, step=1)
    cols_a = st.number_input("Number of columns in Matrix A", min_value=1, step=1)
    
    # This builds the input fields for Matrix A based on the number of rows and columns specified by the user.
    columns_a = st.columns(cols_a)
    matrix_a = []
    for i in range(rows_a):
        row = []
        for j in range(cols_a):
            with columns_a[j]:
                col_values = st.number_input(f"{i+1}, {j+1}", step=0.1, key=f"A_{i}_{j}")
                row.append(float(col_values))
        if row:
            matrix_a.append(row)
            
    # Input for Matrix B
    st.subheader("Matrix B")
    rows_b = st.number_input("Number of rows in Matrix B", min_value=1, step=1)
    cols_b = st.number_input("Number of columns in Matrix B", min_value=1, step=1)
    
    # This builds the input fields for Matrix B based on the number of rows and columns specified by the user.
    columns_b = st.columns(cols_b)
    matrix_b = []
    for i in range(rows_b):
        row = []
        for j in range(cols_b):
            with columns_b[j]:
                col_values = st.number_input(f"{i+1}, {j+1}", step=0.1, key=f"B_{i}_{j}")
                row.append(float(col_values))
        if row:
            matrix_b.append(row)
    
    if matrix_a and matrix_b:
        A = np.array(matrix_a)
        B = np.array(matrix_b)
        
        try:
            result = matrix_addition(A, B)
            st.subheader("Result of A + B")
            st.write(result)
        except ValueError as e:
            st.error(str(e))
    
    
def matrix_addition(A, B):
    if A.shape != B.shape:
        raise ValueError("Matrices must have the same dimensions for addition.")
    
    return A + B
    
    
if __name__ == "__main__":
    main()