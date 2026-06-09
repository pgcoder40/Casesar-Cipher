import casesar_cipher_logo
def encrypt(original_text,shift_amount):
    cipher_text=""
    for letter in original_text:
        if letter not in alphabets:
            cipher_text+=letter
        else:
            shifted_position=alphabets.index(letter)+shift_amount
            shifted_position %=len(alphabets)# len(alphabet) starts from 0-25 in the case of out of bound error ex:(z)
            cipher_text+=alphabets[shifted_position]
    print(f"Here is the encoded result : {cipher_text}")
def decrypt(original_text,shift_amount):
    cipher_text = ""
    for letter in original_text:
        if letter not in alphabets:
            cipher_text += letter
        else:
            shifted_position=alphabets.index(letter)-shift_amount# index starts from (0-25) for a = 0
            shifted_position %=len(alphabets)# (4 % 26 = 4) & (34 % 26 = 9) logic behind in the line
            cipher_text+=alphabets[shifted_position]
    print(f"Here is the decoded result : {cipher_text}")
def caesar(path,original_text,original_shift):
    if path=="encode":
        encrypt(original_text,original_shift)
    elif path=="decode":
        decrypt(original_text,original_shift)
while True:
    alphabets =  [chr(i) for i in range(97, 123)]
    print(casesar_cipher_logo.logo)
    direction=input("type 'encode' to encrypt, type 'decode' to decrypt: \n").lower()
    text=input("type your message :\n").lower()
    shift=int(input("type the shift number:\n"))
    caesar(direction,text,shift)
    once=input("Type 'yes' if you want to go again, otherwise type 'no':\n").lower()
    if once!="yes":
        print("Thank you😊")
        break

