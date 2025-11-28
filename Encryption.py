import random
alphabet = [chr(ord('a') + x) for x in range(26)] + [chr(ord('A') + x) for x in range(26)]
#print(alphabet)


def menu():
    print("menu\n1.Encrypt\n2.Decrypt")
    choice1 = input("What do you want to do?: ")
    while choice1 != '1' and choice1 != '2':
        choice1 = input("What do you want to do?: ")
    if choice1 == '1':
        print('\nEncryption\n1.Caesar Cipher\n2.Vernam Cipher')
        choice2 = input("What do you want to do?: ")
        while choice2 != '1' and choice2 != '2':
            choice2 = input("What do you want to do?: ")
        encryption(choice2)
    else:
        decryption()


def encryption(choice2):
    if choice2 == '1':

        # Caesar Cipher

        encrypted = ""
        text = input("Enter a text do encrypt: ")
        length = len(text)
        key = random.randint(1, 25)  # gets a key that is random
        for x in range(length):
            if text[x].isalpha():  # checks that the character is a letter
                character = chr(ord(text[x]) + key)  # moves right amount of spaces as the key
                if character.isalpha() is False or text[x].isupper() and character.islower():
                    character = chr(ord(character)-26)  # if the key goes out (z) of range it starts from a
                    encrypted = encrypted + character
                else:
                    encrypted = encrypted + character
            else:
                encrypted = encrypted + text[x]  # if not a letter it adds it
        print(encrypted)
        print(key)
        encryption_file = open('encryption', 'w')
        encryption_file.write('Caesar Cipher\n')
        encryption_file.write(str(key) + '\n')
        encryption_file.write(encrypted)
        encryption_file.close()
    else:

        # Vernam cipher
        encryption_file = open('encryption', 'w')
        encryption_file.write('Vernam Cipher\n')
        text = input("Enter a text do encrypt: ")
        length = len(text)
        key = ''
        encrypted = []
        for i in range(length):
            key = key + alphabet[random.randint(0, 51)]
            print(key)
        encryption_file.write(str(key) + '\n')
        for x in range(length):
            cipher = ord(text[x]) ^ ord(key[x])
            encrypted.append(chr(cipher))
            encryption_file.write(str(cipher))
            encryption_file.write('\n')
        print(encrypted)
        print(key)

        encryption_file.close()


def decryption():
    caesar_cipher = False
    encryption_file = open('encryption', 'r')
    if encryption_file.readline() == 'Caesar Cipher\n':
        caesar_cipher = True

    if caesar_cipher is True:
        key = encryption_file.readline()
        text = encryption_file.readline()
        encrypted = ''
        length = len(text)
        for x in range(length):
            if text[x].isalpha():  # checks that the character is a letter
                character = chr(ord(text[x]) - int(key))  # moves left amount of spaces as the key
                if character.isalpha() is False or text[x].islower() and character.isupper():
                    character = chr(ord(character) + 26)  # if the key goes out (z) of range it starts from a
                    encrypted = encrypted + character
                else:
                    encrypted = encrypted + character
            else:
                encrypted = encrypted + text[x]  # if not a letter it adds it
        print(encrypted, "(decrypted from Caesar)")
    else:
        key = encryption_file.readline()
        length = len(key)
        print(key)
        encrypted = ''
        for x in range(length-1):
            text = encryption_file.readline()
            cipher = int(text[:-1]) ^ ord(key[x])
            encrypted += chr(cipher)
        print(encrypted, '(decrypted from Vernam)')


menu()
