# this code is a simple implementation of the caesar cipher, which is a type of substitution cipher where each letter in the plaintext is shifted a certain number of places down the alphabet. The code includes functions for both encryption and decryption.

def caesar(text, shift,encrypt=True):

    # to make sure that the shift value is an integer and between 0 and 25
    if not isinstance(shift, int):
        print("Shift value must be an integer.")

    if shift < 0 or shift > 25:
        print("Shift value must be between 0 and 25.")

    alphabet = "abcdefghijklmnopqrstuvwxyz"

    # for decryption, we will shift the alphabet to the left by the same number of positions
    if not encrypt:
        shift = -shift

    # we will shift the alphabet by 6 positions to the right
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]

    # create a translation table with str.maketrans() method and inslude both lowercase and uppercase letters
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())

    # translate the text using .translate() method and the translation table
    encrypted_text = text.translate(translation_table)
    return encrypted_text

# make the encrypt and decrypt functions that will call the caesar function with the appropriate parameters
def encrypt(text, shift):
    return caesar(text, shift)

def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)

# test the functions
encrypted_text = encrypt("My Name is John", 6)
print(encrypted_text)

decrypted_text = decrypt(encrypted_text, 6)
print(decrypted_text)

# the key is the number of positions to shift the alphabet, which is 6 in this case. The encrypted text will be "Se Tgsk oy Pstn" and the decrypted text will be "My Name is John".
# with change shift to minus, the encrypted text will be "Gq Huwg cm Dgfl" and the decrypted text will be "My Name is John".

# have fun with the caesar cipher!