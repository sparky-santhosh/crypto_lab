from flask import Flask, render_template_string, request
import numpy as np
import re

app = Flask(__name__)

# --- CIPHER LOGIC FUNCTIONS ---

def shift_cipher(text, key, mode):
    res = ""
    try:
        s = int(key) if mode == 'encrypt' else -int(key)
        for char in text:
            if char.isalpha():
                start = 65 if char.isupper() else 97
                res += chr((ord(char) - start + s) % 26 + start)
            else: res += char
        return res
    except: return "Error: Shift key must be an integer."

def playfair_prepare_text(text):
    text = re.sub(r'[^A-Z]', '', text.upper().replace('J', 'I'))
    res = ""
    i = 0
    while i < len(text):
        res += text[i]
        if i + 1 < len(text) and text[i] == text[i+1]:
            res += 'X'
            i += 1
        elif i + 1 < len(text):
            res += text[i+1]
            i += 2
        else:
            res += 'X'
            i += 1
    return [res[i:i+2] for i in range(0, len(res), 2)]

def playfair_cipher(text, key_str, mode):
    # Create 5x5 Grid
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    key_str = "".join(dict.fromkeys(key_str.upper().replace('J', 'I') + alphabet))
    grid = [key_str[i:i+5] for i in range(0, 25, 5)]
    coords = {char: (r, c) for r, row in enumerate(grid) for c, char in enumerate(row)}

    pairs = playfair_prepare_text(text)
    res = ""
    shift = 1 if mode == 'encrypt' else -1

    for a, b in pairs:
        r1, c1 = coords[a]
        r2, c2 = coords[b]
        if r1 == r2: # Same row
            res += grid[r1][(c1 + shift) % 5] + grid[r2][(c2 + shift) % 5]
        elif c1 == c2: # Same column
            res += grid[(r1 + shift) % 5][c1] + grid[(r2 + shift) % 5][c2]
        else: # Rectangle
            res += grid[r1][c2] + grid[r2][c1]
    return res

def hill_cipher(text, key_str, mode):
    try:
        n = int(len(key_str)**0.5)
        if n*n != len(key_str): return "Error: Hill key must be a square length (4, 9...)"
        key_nums = np.array([ord(c.upper()) - 65 for c in key_str]).reshape(n, n)

        text = re.sub(r'[^A-Z]', '', text.upper())
        while len(text) % n != 0: text += 'X'
        text_nums = [ord(c) - 65 for c in text]

        res = ""
        if mode == 'encrypt':
            for i in range(0, len(text_nums), n):
                block = np.array(text_nums[i:i+n]).reshape(n, 1)
                res += "".join(chr(int(x) + 65) for x in (np.dot(key_nums, block) % 26).flatten())
        else:
            return "Decryption requires modular inverse (Complex for basic demo)"
        return res
    except Exception as e: return f"Error: {str(e)}"

# --- HTML TEMPLATE ---

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Crypto Toolkit</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #f4f7f6; display: flex; justify-content: center; padding: 50px; }
        .card { background: black; padding: 30px; border-radius: 12px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); width: 450px; }
        h2 { color: #2c3e50; text-align: center; }
        input, select, button { width: 100%; padding: 12px; margin: 10px 0; border: 1px solid #ddd; border-radius: 6px; box-sizing: border-box; }
        button { background: #3498db; color: white; border: none; cursor: pointer; font-weight: bold; }
        button:hover { background: #2980b9; }
        .result { background: white; padding: 15px; border-left: 5px solid #3498db; margin-top: 20px; word-wrap: break-word; }
    </style>
</head>
<body>
    <div class="card">
        <h2>Cipher Toolkit</h2>
        <form method="POST">
            <input type="text" name="text" placeholder="Enter Message..." required>
            <select name="type">
                <option value="shift">Shift Cipher (Caesar)</option>
                <option value="playfair">Playfair Cipher</option>
                <option value="hill">Hill Cipher (Encrypt Only)</option>
            </select>
            <input type="text" name="key" placeholder="Key (e.g. 3 or 'KEYWORD')" required>
            <div style="display: flex; gap: 10px;">
                <button type="submit" name="mode" value="encrypt">Encrypt</button>
                <button type="submit" name="mode" value="decrypt" style="background:#2ecc71;">Decrypt</button>
            </div>
        </form>
        {% if result %}
            <div class="result"><strong>Result:</strong><br>{{ result }}</div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        text = request.form.get("text")
        key = request.form.get("key")
        mode = request.form.get("mode")
        ctype = request.form.get("type")
        if ctype == "shift": result = shift_cipher(text, key, mode)
        elif ctype == "playfair": result = playfair_cipher(text, key, mode)
        elif ctype == "hill": result = hill_cipher(text, key, mode)
    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(debug=True)
