import base64

data = open("ciphertext.bin").read().strip()
for i in range(3):
    data = base64.b64decode(data)
print(data)


# the expected flag is: shellmates{You_D1d_w3LL_Tru5ting_mE}
