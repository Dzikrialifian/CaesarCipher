# CaesarCipher

This implementation use a basic logic of *Caesar Chiper* with basic syntax of Python.
Some basic concepts of Python which is applied in this project includes:
- *Function* : Wrapping the encryption and decryption logic to make it easily reusable
- *Default Argument* : set default parameter values at function
- *Conditional Statement* : to ensure that parameters input according to format
- *String Slicing* : utilize alphabet truncation to create key sequences for encryption and decryption
- *Built in function* :
    - str.maketrans() : to create a character mapping table for the text you want to encrypt/decrypt
    - translate() : to translate text efficiently based on the table from str.maketrans()

This project implements the Caesar Cipher algorithm by shifting each alphabetic character in the input text by a specified number of positions.

The program follows these steps:

- **Validate the shift value** to ensure it is an integer between 0 and 25.
- **Determine the operation:**
    - For encryption, the alphabet is shifted to the right.
    - For decryption, the shift value is converted to a negative value to reverse the process.
- **Generate a shifted alphabet** based on the given shift.
- **Create a translation table** using Python's str.maketrans() function, mapping each original character to its shifted counterpart.
- **Translate the input text** with the .translate() method while preserving uppercase and lowercase letters.
- **Return the encrypted or decrypted result.**
