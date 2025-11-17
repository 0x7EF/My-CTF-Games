data = open("ciphertext.bin", "rb").read()
for k in range(256):
    plaintext = bytes([b ^ k for b in data])
    if plaintext.startswith(b"shellmates{"):
        print("Key:", k, "Plaintext:", plaintext)

# the key used is 0x7e
# the expected output is the following:
# Key: 126 Plaintext: b'shellmates{Ch1k0uR_Ta3_XOR}'
