import streamlit as st
import random

def gcd_euclidean(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def fermat_primality_test(n, k=2):
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0: return False
    for _ in range(k):
        a = random.randint(2, n - 2)
        if pow(a, n - 1, n) != 1:
            return False
    return True

def miller_rabin(n, k=10):
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0: return False
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2
    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

st.sidebar.title("Select Algorithm")
page = st.sidebar.selectbox("Choose one:", ["GCD (Euclid)", "Fermat Test", "Miller-Rabin"])

if page == "GCD (Euclid)":
    st.header("Greatest Common Divisor")
    col1, col2 = st.columns(2)
    num_a = col1.number_input("Number A", value=48)
    num_b = col2.number_input("Number B", value=18)
    if st.button("Calculate GCD"):
        res = gcd_euclidean(abs(int(num_a)), abs(int(num_b)))
        st.info(f"The GCD is: {res}")

elif page == "Fermat Test":
    st.header("Fermat Primality Test")
    col1, col2 = st.columns(2)
    n = col1.number_input("Check Number", value=17)
    k = col2.number_input("Iterations (k)", value=2)
    if st.button("Run Fermat Test"):
        if fermat_primality_test(int(n), int(k)):
            st.success("Prime")
        else:
            st.error("Composite")

elif page == "Miller-Rabin":
    st.header("Miller-Rabin Test")
    col1, col2 = st.columns(2)
    n = col1.number_input("Check Number", value=17)
    k = col2.number_input("Iterations (k)", value=5)
    if st.button("Run Miller-Rabin"):
        if miller_rabin(int(n), int(k)):
            st.success("Prime")
        else:
            st.error("Composite")
