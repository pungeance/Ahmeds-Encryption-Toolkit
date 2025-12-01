import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
import tkinter as tk  # Keep this for Text widgets, as ttk doesn't have a replacement for Text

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
    input_text.delete("1.0", tk.END)
    key_entry.delete(0, tk.END)
    output_text.delete("1.0", tk.END)
    mode_var.set("Encrypt")

# --- GUI SETUP (The Spunky Part) ---

# Create the main window with the "cyborg" theme
root = ttk.Window(themename="cyborg") 
root.title("Ahmed's Encryption Toolkit")
root.geometry("600x750")

# Main Container Frame for padding
main_frame = ttk.Frame(root, padding=20)
main_frame.pack(fill=BOTH, expand=YES)

# Title Label
title_lbl = ttk.Label(main_frame, text="Ahmed's Encryption Toolkit", font=("Helvetica", 18, "bold"), bootstyle="info")
title_lbl.pack(pady=10)

# 1. Select Cipher
ttk.Label(main_frame, text="Select Cipher Algorithm:", bootstyle="inverse-dark").pack(pady=5)
cipher_var = ttk.StringVar(value="Caesar")
cipher_combo = ttk.Combobox(main_frame, textvariable=cipher_var, values=["Caesar", "Vigenere", "Atbash"], state="readonly", bootstyle="info")
cipher_combo.pack(pady=5, fill=X)

# 2. Select Mode (Radio Buttons)
mode_frame = ttk.Labelframe(main_frame, text="Operation Mode", padding=10, bootstyle="info")
mode_frame.pack(pady=10, fill=X)

mode_var = ttk.StringVar(value="Encrypt")
ttk.Radiobutton(mode_frame, text="Encrypt", variable=mode_var, value="Encrypt", bootstyle="info-toolbutton").pack(side=LEFT, padx=20, expand=YES)
ttk.Radiobutton(mode_frame, text="Decrypt", variable=mode_var, value="Decrypt", bootstyle="warning-toolbutton").pack(side=LEFT, padx=20, expand=YES)

# 3. Key Input
ttk.Label(main_frame, text="Key / Shift (Ignore for Atbash):", bootstyle="inverse-dark").pack(pady=5)
key_entry = ttk.Entry(main_frame, bootstyle="success")
key_entry.pack(pady=5, fill=X)

# 4. Message Input
ttk.Label(main_frame, text="Input Message:", bootstyle="inverse-dark").pack(pady=5)
# Note: 'bg' and 'fg' work on standard tk.Text widgets, allowing us to make them dark manually
input_text = tk.Text(main_frame, height=5, width=50, bg="#222", fg="#0f0", insertbackground="white", font=("Consolas", 10))
input_text.pack(pady=5, fill=X)

# 5. Buttons Frame
btn_frame = ttk.Frame(main_frame, padding=10)
btn_frame.pack(pady=10, fill=X)

run_btn = ttk.Button(btn_frame, text="RUN CIPHER", command=run_cipher, bootstyle="success-outline", width=20)
run_btn.pack(side=LEFT, padx=10, expand=YES)

clear_btn = ttk.Button(btn_frame, text="RESET", command=clear_all, bootstyle="danger-outline", width=20)
clear_btn.pack(side=LEFT, padx=10, expand=YES)

# 6. Output
ttk.Label(main_frame, text="Output Result:", bootstyle="inverse-dark").pack(pady=5)
output_text = tk.Text(main_frame, height=5, width=50, bg="#222", fg="#0f0", insertbackground="white", font=("Consolas", 10))
output_text.pack(pady=5, fill=X)

# Footer
ttk.Label(main_frame, text="v1.0 - Secured by Ahmed", font=("Helvetica", 8), bootstyle="secondary").pack(side=BOTTOM, pady=10)

root.mainloop()
