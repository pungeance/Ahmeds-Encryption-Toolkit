import tkinter as tk
from tkinter import ttk, messagebox

# --- CIPHER FUNCTIONS (Unchanged) ---

def caesar_encrypt(msg, shift):
    result = ""
    for ch in msg:
        if ch.isalpha():
            s = shift % 26
            if ch.islower():
                result += chr((ord(ch) - ord('a') + s) % 26 + ord('a'))
            else:
                result += chr((ord(ch) - ord('A') + s) % 26 + ord('A'))
        else:
            result += ch
    return result

def caesar_decrypt(msg, shift):
    return caesar_encrypt(msg, -shift)

def vigenere_encrypt(msg, key):
    result = ""
    key = key.upper()
    key_index = 0
    for ch in msg:
        if ch.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            if ch.islower():
                result += chr((ord(ch) - ord('a') + shift) % 26 + ord('a'))
            else:
                result += chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))
            key_index += 1
        else:
            result += ch
    return result

def vigenere_decrypt(msg, key):
    result = ""
    key = key.upper()
    key_index = 0
    for ch in msg:
        if ch.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            if ch.islower():
                result += chr((ord(ch) - ord('a') - shift) % 26 + ord('a'))
            else:
                result += chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
            key_index += 1
        else:
            result += ch
    return result

def atbash_transform(msg):
    result = ""
    for ch in msg:
        if ch.islower():
            result += chr(ord('z') - (ord(ch) - ord('a')))
        elif ch.isupper():
            result += chr(ord('Z') - (ord(ch) - ord('A')))
        else:
            result += ch
    return result

# --- GUI LOGIC ---

def run_cipher():
    cipher_type = cipher_var.get()
    mode = mode_var.get()
    message = input_text.get("1.0", tk.END).strip()
    key_val = key_entry.get().strip()

    if not message:
        messagebox.showwarning("Input Error", "Please enter a message.")
        return

    result = ""

    if cipher_type == "Caesar":
        if not key_val.lstrip("-").isdigit():
            messagebox.showerror("Key Error", "Caesar shift must be an integer.")
            return
        shift = int(key_val)
        if mode == "Encrypt":
            result = caesar_encrypt(message, shift)
        else:
            result = caesar_decrypt(message, shift)

    elif cipher_type == "Vigenere":
        if not key_val.isalpha():
            messagebox.showerror("Key Error", "Vigenère keyword must be letters only.")
            return
        if mode == "Encrypt":
            result = vigenere_encrypt(message, key_val)
        else:
            result = vigenere_decrypt(message, key_val)

    elif cipher_type == "Atbash":
        result = atbash_transform(message)

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, result)

def clear_all():
    # Clear the message input
    input_text.delete("1.0", tk.END)
    # Clear the key/shift entry
    key_entry.delete(0, tk.END)
    # Clear the output result
    output_text.delete("1.0", tk.END)
    # Reset mode back to Encrypt (optional)
    mode_var.set("Encrypt")

# --- GUI SETUP ---

root = tk.Tk()
root.title("Ahmed's Classical Cipher Toolkit")
root.geometry("500x650")  # Made slightly taller for the extra button

# 1. Select Cipher
ttk.Label(root, text="Select Cipher:").pack(pady=5)
cipher_var = tk.StringVar(value="Caesar")
cipher_combo = ttk.Combobox(root, textvariable=cipher_var, values=["Caesar", "Vigenere", "Atbash"], state="readonly")
cipher_combo.pack(pady=5)

# 2. Select Mode
mode_frame = ttk.Frame(root)
mode_frame.pack(pady=5)
mode_var = tk.StringVar(value="Encrypt")
ttk.Radiobutton(mode_frame, text="Encrypt", variable=mode_var, value="Encrypt").pack(side=tk.LEFT, padx=10)
ttk.Radiobutton(mode_frame, text="Decrypt", variable=mode_var, value="Decrypt").pack(side=tk.LEFT, padx=10)

# 3. Key Input
ttk.Label(root, text="Key / Shift (Ignore for Atbash):").pack(pady=5)
key_entry = ttk.Entry(root, width=40)
key_entry.pack(pady=5)

# 4. Message Input
ttk.Label(root, text="Input Message:").pack(pady=5)
input_text = tk.Text(root, height=5, width=50)
input_text.pack(pady=5)

# 5. Buttons Frame (Run and Clear)
btn_frame = ttk.Frame(root)
btn_frame.pack(pady=10)

run_btn = ttk.Button(btn_frame, text="Run Cipher", command=run_cipher)
run_btn.pack(side=tk.LEFT, padx=10)

clear_btn = ttk.Button(btn_frame, text="Clear All", command=clear_all)
clear_btn.pack(side=tk.LEFT, padx=10)

# 6. Output
ttk.Label(root, text="Output Result:").pack(pady=5)
output_text = tk.Text(root, height=5, width=50)
output_text.pack(pady=5)

root.mainloop()
