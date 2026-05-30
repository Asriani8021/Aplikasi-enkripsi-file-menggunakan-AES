from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import hashlib
import sys

# Fungsi membuat key dari password
def generate_key(password):
    return hashlib.sha256(password.encode()).digest()

# Fungsi Encrypt File
def encrypt_file(input_file, output_file, password):
    key = generate_key(password)

    cipher = AES.new(key, AES.MODE_CBC)

    with open(input_file, 'rb') as file:
        data = file.read()

    encrypted_data = cipher.encrypt(pad(data, AES.block_size))

    with open(output_file, 'wb') as file:
        file.write(cipher.iv)
        file.write(encrypted_data)

    print("File berhasil dienkripsi!")

# Fungsi Decrypt File
def decrypt_file(input_file, output_file, password):
    key = generate_key(password)

    with open(input_file, 'rb') as file:
        iv = file.read(16)
        encrypted_data = file.read()

    cipher = AES.new(key, AES.MODE_CBC, iv)

    decrypted_data = unpad(cipher.decrypt(encrypted_data), AES.block_size)

    with open(output_file, 'wb') as file:
        file.write(decrypted_data)

    print("File berhasil didekripsi!")

# Menu Program
while True:
    print("\n===== APLIKASI AES FILE =====")
    print("1. Encrypt File")
    print("2. Decrypt File")
    print("3. Exit")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        input_file = input("Masukkan nama file asli: ")
        output_file = input("Masukkan nama file hasil encrypt: ")
        password = input("Masukkan password/key: ")

        encrypt_file(input_file, output_file, password)

    elif pilihan == "2":
        input_file = input("Masukkan file terenkripsi: ")
        output_file = input("Masukkan nama file hasil decrypt: ")
        password = input("Masukkan password/key: ")

        decrypt_file(input_file, output_file, password)

    elif pilihan == "3":
        print("Program selesai. Terima kasih!")
        sys.exit()

    else:
        print("Pilihan tidak tersedia!")