# Caesar Cipher Encryption and Decryption

def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    return result


def decrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base - shift) % 26 + shift_base)
        else:
            result += char
    return result


# User input
message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

# Encrypt
encrypted = encrypt(message, shift)
print("Encrypted Message:", encrypted)

# Decrypt
decrypted = decrypt(encrypted, shift)
print("Decrypted Message:", decrypted)