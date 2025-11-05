# xor_encrypt_to_c_array.py
def xor_bytes(data: bytes, key: bytes) -> bytes:
    return bytes(data[i] ^ key[i % len(key)] for i in range(len(data)))

def to_c_array(byte_seq: bytes) -> str:
    return ", ".join(f"0x{b:02X}" for b in byte_seq)

if __name__ == "__main__":
    plaintext = input("Enter plaintext: ").encode('utf-8')
    key = input("Enter key: ").encode('utf-8')
    encrypted = xor_bytes(plaintext, key)
    print("Encrypted bytes array:")
    print("{ " + to_c_array(encrypted) + " };")
    print(f"Length = {len(encrypted)} bytes")
