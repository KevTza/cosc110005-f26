'''
Create a simple Python application following the requirements below to allow a user to encode a piece of text 
using a cipher, or to decode the text using the same cipher. A “cipher” is a method of making a coded message 
that can be “deciphered” – usually the input to a cipher is the message to encode and some kind of “key” value 
that makes it make sense. 

In your program, after the user picks whether they are encoding or decoding the text, the user will enter text 
and it will either be encoded or decoded. Since your program allows both encoding and decoding, you will be 
able to (partly) test if the cypher works using just your own program. 

Detailed Requirements: 
• Initial prompt: When the program starts the user is prompted to enter “1” to encode, “2” to decode, or 
“3” to exit. 

• If the user inputs “1”: 
o Accept one text input from the user; validation of this input may not be necessary 
o Pass the user’s text input to an “encode” function 
o Print the encoded text string that was returned by the “encode” function 
o Do the initial prompt again 

• If the user inputs “2”: 
o Accept one text input from the user; validation of this input may not be necessary 
o Pass the user’s text input to an “decode” function 
o Print the decoded text string that was returned by the “decode” function 
o Do the initial prompt again 

• If the user inputs “3”: 
o End the program 

• If the user inputs anything other than “1”, “2” or “3”, re-prompt them with the initial prompt again.
'''

ENGLISH = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
           'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

ALBHED  = ['Y', 'P', 'L', 'T', 'A', 'V', 'K', 'R', 'E', 'Z', 'G', 'M', 'S', 'H', 'U', 'B', 'X', 'N', 'C', 'D', 'I', 'J', 'F', 'Q', 'O', 'W',
           'y', 'p', 'l', 't', 'a', 'v', 'k', 'r', 'e', 'z', 'g', 'm', 's', 'h', 'u', 'b', 'x', 'n', 'c', 'd', 'i', 'j', 'f', 'q', 'o', 'w']

encode = "encode"
decode = "decode"
z = False


def convert(method, base, target):
    x = False
    y = False

    def cypher(text):

        result = ""
        for character in text:
            if character in base:
                position = base.index(character)
                result += target[position]
            else:
                result += character
        return result
            
    phrase = str(input(f"Please enter what you would like to {method}.\n"))

    while x == False:
        try:
            repetitions = int(input(f"How many times would you like to {method}?\n"))
            if repetitions <= 0:
                raise ValueError
            x = True
        except ValueError:
            print("Please enter an integer higher than zero.\n")

    current_phrase = phrase

    for revolution in range(repetitions):
        current_phrase = cypher(current_phrase)

    print(f"Your original phrase:\n{phrase}\nYour new phrase after {repetitions} {method}s.\n{current_phrase}")
        

while z == False:
    print("This program will encode and decode between English and Albhed, doing so as many times in repetition as you choose.")

    try:
        decision = int(input("Please chose from the following options:\n1. Encode\n2. Decode\n3. Exit\n"))

        if decision == 1:
            convert(encode,ENGLISH,ALBHED)
        elif decision == 2:
            convert(decode,ALBHED,ENGLISH)
        elif decision == 3:
            str(input("Thank you for using this program. Press enter to exit."))
            z = True
        else:
            raise ValueError
    except ValueError:
        print("Please enter a valid number from the options provided.")