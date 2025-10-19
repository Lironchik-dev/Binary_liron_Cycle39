

def read_file_as_bytes(file):
    with open(file, 'rb') as f:
        result = f.read()
    return result

def encrypt_by_xor(message, key):
    result = bytearray()
    for bite in message:
        result.append(bite ^ key)
    return result

def write_an_encrypted_file(enc_message, file_name):
    with open(file_name, 'wb') as enc_f:
        enc_f.write(enc_message)
        print("The message was successfully encrypted!")

def main():
    file_path = r"not_encrypted_message.txt"
    key = 5
    message = read_file_as_bytes(file_path)
    encrypted_message = encrypt_by_xor(message, key)
    write_an_encrypted_file(encrypted_message, "Encrypted_message.txt")

if __name__ == "__main__":
    main()