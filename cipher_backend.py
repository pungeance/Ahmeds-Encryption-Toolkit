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
            # a ↔ z, b ↔ y, ..., z ↔ a
            result += chr(ord('z') - (ord(ch) - ord('a')))
        elif ch.isupper():
            # A ↔ Z, B ↔ Y, ..., Z ↔ A
            result += chr(ord('Z') - (ord(ch) - ord('A')))
        else:
            result += ch
    return result

def main():
    while True:
        print("\n=== Ahmed's Classical Cipher Toolkit ===")
        print("1) Caesar")
        print("2) Vigenere")
        print("3) Atbash")
        print("4) Quit")
        cipher_choice = input("Enter 1, 2, 3, or 4: ").strip()

        if cipher_choice == "4":
            print("Thank you for using Ahmed's Classical Cipher Toolkit. Goodbye!")
            break

        if cipher_choice not in {"1", "2", "3"}:
            print("Invalid cipher choice. Please try again.")
            continue

        # Encrypt or decrypt?
        print("\nMode:")
        print("1) Encrypt")
        print("2) Decrypt")
        mode = input("Enter 1 or 2: ").strip()

        if mode not in {"1", "2"}:
            print("Invalid mode choice. Please try again.")
            continue

        msg = input("\nEnter message: ")

        if cipher_choice == "1":  # Caesar
            shift_str = input("Enter shift value (integer): ").strip()
            if not shift_str.lstrip("-").isdigit():
                print("Invalid shift value. Must be an integer.")
                continue
            shift = int(shift_str)

            if mode == "1":  # encrypt
                result = caesar_encrypt(msg, shift)
                print("Encrypted:", result)
            else:           # decrypt
                result = caesar_decrypt(msg, shift)
                print("Decrypted:", result)

        elif cipher_choice == "2":  # Vigenere
            key = input("Enter keyword (letters only): ").strip()
            if not key.isalpha():
                print("Invalid keyword. Must contain only letters.")
                continue

            if mode == "1":  # encrypt
                result = vigenere_encrypt(msg, key)
                print("Encrypted:", result)
            else:           # decrypt
                result = vigenere_decrypt(msg, key)
                print("Decrypted:", result)

        elif cipher_choice == "3":  # Atbash
            # Atbash uses same function for encrypt/decrypt
            result = atbash_transform(msg)
            if mode == "1":
                print("Encrypted:", result)
            else:
                print("Decrypted:", result)


if __name__ == "__main__":
    main()
