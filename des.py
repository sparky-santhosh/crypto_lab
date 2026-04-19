import streamlit as st

# --- S-DES Constants & Logic ---
P10 = (3, 5, 2, 7, 4, 10, 1, 9, 8, 6)
P8 = (6, 3, 7, 4, 8, 5, 10, 9)
P4 = (2, 4, 3, 1)
IP = (2, 6, 3, 1, 4, 8, 5, 7)
IP_INV = (4, 1, 3, 5, 7, 2, 8, 6)
EXP = (4, 1, 2, 3, 2, 3, 4, 1)
S0 = [[1, 0, 3, 2], [3, 2, 1, 0], [0, 2, 1, 3], [3, 1, 3, 2]]
S1 = [[0, 1, 2, 3], [2, 0, 1, 3], [3, 0, 1, 0], [2, 1, 0, 3]]

def permute(bits, table):
    return "".join(bits[i-1] for i in table)

def sdes_encrypt(pt, key_10):
    # Key Gen
    p10 = permute(key_10, P10)
    l, r = p10[:5], p10[5:]
    l1, r1 = l[1:]+l[:1], r[1:]+r[:1]
    k1 = permute(l1+r1, P8)
    l2, r2 = l1[2:]+l1[:2], r1[2:]+r1[:2]
    k2 = permute(l2+r2, P8)
    
    # Feistel rounds
    def fk(bits, k):
        L, R = bits[:4], bits[4:]
        ep = permute(R, EXP)
        x = bin(int(ep, 2) ^ int(k, 2))[2:].zfill(8)
        s0_out = bin(S0[int(x[0]+x[3],2)][int(x[1]+x[2],2)])[2:].zfill(2)
        s1_out = bin(S1[int(x[4]+x[7],2)][int(x[5]+x[6],2)])[2:].zfill(2)
        p4 = permute(s0_out + s1_out, P4)
        return bin(int(L, 2) ^ int(p4, 2))[2:].zfill(4) + R

    state = permute(pt, IP)
    state = fk(state, k1)
    state = state[4:] + state[:4] # Swap
    state = fk(state, k2)
    return permute(state, IP_INV)

# --- AES-128 Mini Logic (S-Box & XOR) ---
SBOX = [0x63, 0x7c, 0x77, 0x7b, 0xf2, 0x6b, 0x6f, 0xc5, 0x30, 0x01, 0x67, 0x2b, 0xfe, 0xd7, 0xab, 0x76]

def aes_round_demo(text, key):
    # Convert to 16-byte blocks
    data = [ord(c) for c in text.ljust(16)[:16]]
    k_bytes = [ord(c) for c in key.ljust(16)[:16]]
    # AddRoundKey (XOR)
    state = [d ^ k for d, k in zip(data, k_bytes)]
    # SubBytes
    state = [SBOX[b % 16] for b in state]
    return "".join(f"{b:02x}" for b in state)

# --- Streamlit UI ---
st.set_page_config(page_title="Manual Crypto Tool")
st.title(" AES & DES ")

algo = st.selectbox("Select Encryption Algorithm", ["S-DES (Binary)", "AES-128 (Hex Output)"])

if algo == "S-DES (Binary)":
    pt = st.text_input("Plaintext (8 bits)", "11010111")
    key = st.text_input("Key (10 bits)", "1010000010")
    if st.button("Run DES"):
        result = sdes_encrypt(pt, key)
        st.success(f"DES Ciphertext: {result}")

else:
    txt = st.text_input("Plaintext Message", "Hello AES")
    key = st.text_input("Secret Key", "MySecretKey123")
    if st.button("Run AES Round"):
        result = aes_round_demo(txt, key)
        st.success(f"AES Ciphertext (Hex): {result}")
