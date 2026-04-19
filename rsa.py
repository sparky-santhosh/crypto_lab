import streamlit as st

# --- Helper Functions ---
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    return None

# --- App Config ---
st.set_page_config(page_title="Crypto Demo", layout="wide")
st.sidebar.title("Navigation")
page = st.sidebar.radio("Select Algorithm", ["RSA Encryption", "Diffie-Hellman Exchange"])

# --- RSA Logic ---
if page == "RSA Encryption":
    st.title("RSA Encryption")
    st.info("Uses a Public Key for encryption and a Private Key for decryption.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("1. Key Generation")
        p = st.number_input("Prime p", value=17)
        q = st.number_input("Prime q", value=11)
        n = p * q
        phi = (p - 1) * (q - 1)

        e_options = [i for i in range(2, phi) if gcd(i, phi) == 1]
        e = st.selectbox("Public Exponent (e)", e_options, index=0)
        d = mod_inverse(e, phi)

        st.code(f"Public Key: (e={e}, n={n})\nPrivate Key: (d={d}, n={n})")

    with col2:
        st.subheader("2. Encryption/Decryption")
        msg = st.number_input("Message (Number < n)", value=42)

        if st.button("Calculate"):
            if msg >= n:
                st.error(f"Message must be smaller than n ({n})")
            else:
                cipher = pow(msg, e, n)
                decrypted = pow(cipher, d, n)
                st.success(f"Ciphertext (c = m^e mod n): {cipher}")
                st.success(f"Decrypted (m = c^d mod n): {decrypted}")

# --- Diffie-Hellman Logic ---
else:
    st.title("Diffie-Hellman Key Exchange")
    st.info("Establishing a shared secret over an insecure channel.")

    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("Shared Parameters")
        P = st.number_input("Public Prime (P)", value=23)
        G = st.number_input("Public Base (G)", value=5)

        st.subheader("Alice's Side")
        priv_a = st.slider("Alice's Private Key (a)", 1, P-1, 6)
        pub_a = pow(G, priv_a, P)
        st.write(f"Alice's Public Key (A): **{pub_a}**")

    with col_b:
        st.subheader("Bob's Side")
        # Adding empty space to align with Alice's inputs
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        priv_b = st.slider("Bob's Private Key (b)", 1, P-1, 15)
        pub_b = pow(G, priv_b, P)
        st.write(f"Bob's Public Key (B): **{pub_b}**")



    # Shared Secret Calculation
    secret_a = pow(pub_b, priv_a, P)
    secret_b = pow(pub_a, priv_b, P)

    st.subheader("Resulting Shared Secret")
    st.write(f"Alice computes (B^a mod P): **{secret_a}**")
    st.write(f"Bob computes (A^b mod P): **{secret_b}**")

    if secret_a == secret_b:
        st.success(f"Common Secret Key: {secret_a}")
