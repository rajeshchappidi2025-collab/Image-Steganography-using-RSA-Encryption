from Crypto.PublicKey import RSA

# Generate RSA key pair
mykey = RSA.generate(2048)

# Export the private key to a file
with open("myprivatekey.pem", "wb") as f:
    f.write(mykey.export_key())

# Export the public key to a file
with open("mypublickey.pem", "wb") as f:
    f.write(mykey.publickey().export_key())