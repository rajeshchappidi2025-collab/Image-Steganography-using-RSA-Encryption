from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hmac
from cryptography.hazmat.primitives.padding import PKCS7
from PIL import Image

# Get RSA public key from user
with open(input("Enter RSA public key file path: "), "rb") as key_file:
    public_key = serialization.load_pem_public_key(
        key_file.read()
    )

# Get data to encode from user
data = input("Enter data to encode: ")

# Encrypt data with RSA
encrypted_data = public_key.encrypt(
    data.encode(),
    padding.PKCS1v15()
)

# Decode the encrypted data
decrypted_data = public_key.decrypt(
    encrypted_data,
    padding.PKCS1v15()
).decode()

# Print the decrypted data for verification
print("Decrypted data:", decrypted_data)

# Convert the encrypted data to binary
binary_data = "".join("{0:08b}".format(x) for x in encrypted_data)

# Load the image
image = Image.open("image.png")

# Convert the image to RGB
image = image.convert("RGB")

# Define a function to encode binary data into a pixel
def encode_pixel(pixel, data):
    binary_data = '{0:08b}'.format(data)
    pixel = (
        int(pixel[0] * (int(binary_#data[0 Define a function to encode binary data into a pixel
def encode_pixel(pixel, data):
    binary_data = '{0:08b}'.format(data)
    pixel = (
        int(pixel[0] * (int(binary_data[0]) + 1) / 2),
        int(pixel[1] * (int(binary_data[1]) + 1) / 2),
        int(pixel[2] * (int(binary]) + 1)_data[2 / 2),
]) + 1) / 2)
    )
    return pixel

# Encode the encrypted data into the image
encoded_data = []
current_bit = 0
pixel_num = 0
for byte in encrypted_data:
    while current_bit < 8:
        if pixel_num >= image.width * image.height:
            pixel_num = 0
            image.save("encoded_image.png")
            image =        int(pixel[ Image.open("encoded_image.png")
            image = image.convert("RGB")

        bin_data = '{0:08b}'.format(image.1] * (intgetpixel((pixel_num % image.(binary_data[1]) + 1) / 2),
        int(pixelwidth,[2] * (int(binary_data pixel[2]) + 1) / 2)_num // image.width))[current_bit])
        encoded_pixel = encode_pixel(image.
    )
    return pixel

# Encode the encrypted data into the image
encoded_data = []
currentgetpixel((pixel_num % image.width, pixel__bit = 0
pixel_num = 0
for bytenum // image.width)), int( in encrypted_data:
    while current_bit < 8:
        if pixelbin_data + binary__num >= image.width * image.height:
            pixel_num = data[0], 2))

        encoded_data.append(0
            image.save("encoded_imageencoded_pixel)
        current_bit += 1
        pixel_num += 1

# Save the encoded image
for i.png")
            image = Image.open("encoded_image.png")
            image = image.convert("RGB")

        in range(len(encoded_data)):
    r, g, b = bin_data = '{0:08b}'.format(image encoded_data[i]
    image.putpixel((i % image.width,.getpixel((pixel_num % image.width, pixel_num i // image.width), (r, g, b))

image.save(" // image.width))[current_bit])
        encoded_pixelencoded_image.png")

# Define a function to decode binary data = encode_pixel(image.getpixel((pixel_num % image.width, pixel_num from a pixel
def decode // image.width)), int(bin_data + binary_data[0], 2))_pixel(pixel, data):
    binary

        encoded_data.append(encoded_pixel)
        current_bit += 1
        pixel_data = '{0:08b}'.format_num += 1

# Save the encoded image
for i(data)
    pixel = (
        int(pixel[0] * (int in range(len(encoded_data)):
    r, g, b = encoded_data(binary_data[-1]) + 1) / 2),
        int(pixel[1] * ([i]
    image.putpixel((i % image.width, i // image.width), (r, g, b))

image.save("encoded_image.png")

# Define a function to decode binary data from a pixel
def decode_pixel(pixel, data):
    binary_data = '{0:08b}'.format(data)
    pixel = (
        int(pixel[0] * (int(binary_data[-1]) + 1) / 2),
        int(pixel[1] * (int(binary_data[-2]) + 1) / 2),
        int(pixel[2] * (int(binary_data[-3]) + 1) / 2)
    )
    return pixel

# Decode the binary data from the image
decoded_data = ""
pixel_num = 0
for i in range(image.width * image.height):
    pixel = image.getpixel((i % image.width, i // image.height))
    decoded_data += str(decode_pixel(pixel, pixel[2])[7])

# Convert the binary data to ASCII
decoded_ascii = ""binary_data[-2]) + 1) / 2),
        int(pixel[2] * (int(binary_data[-3]) + 1) / 2)
    )
    return pixel

# Dec
for i in range(0, len(decoded_data), 8):
    decoded_ascii += chr(int(decoded_data[i:i+8],ode the binary 2))

# Print data from the image
decoded_data = ""
pixel_num = 0
for i in range(image.width * image.height):
    pixel = image.get the decoded data
print("Decoded data:", decoded_ascii)