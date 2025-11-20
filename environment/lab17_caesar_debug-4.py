def getDoubleAlphabet(alphabet):
    return alphabet + alphabet

def getMessage():
    return input("Please enter a message to encrypt: ")

def getCipherKey():
    return int(input("Please enter a key (whole number from 1-25): "))

def encryptMessage(message, cipherKey, alphabet):
    encryptedMessage = ""
    uppercaseMessage = message.upper()

    for currentCharacter in uppercaseMessage:
        if currentCharacter in alphabet:
            position = alphabet.find(currentCharacter)
            # garante que índice nunca fique fora do alfabeto
            newPosition = (position + cipherKey) % 26
            encryptedMessage += alphabet[newPosition]
        else:
            encryptedMessage += currentCharacter

    return encryptedMessage

def decryptMessage(message, cipherKey, alphabet):
    return encryptMessage(message, -cipherKey, alphabet)

def runCaesarCipherProgram():
    myAlphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    print(f'Alphabet: {myAlphabet}')
    myAlphabet2 = getDoubleAlphabet(myAlphabet)
    print(f'Alphabet2: {myAlphabet2}')
    myMessage = getMessage()
    print(myMessage)
    myCipherKey = getCipherKey()
    print(myCipherKey)
    myEncryptedMessage = encryptMessage(myMessage, myCipherKey, myAlphabet)
    print(f'Encrypted Message: {myEncryptedMessage}')
    myDecryptedMessage = decryptMessage(myEncryptedMessage, myCipherKey, myAlphabet)
    print(f'Decrypted Message: {myDecryptedMessage}')

runCaesarCipherProgram()
