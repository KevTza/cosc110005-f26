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

ALBHED  = ['Y', 'P', 'L', 'T', 'A', 'V', 'K', 'R', 'E', 'Z', 'G', 'K', 'S', 'H', 'U', 'B', 'X', 'N', 'C', 'D', 'I', 'J', 'F', 'Q', 'O', 'W',
           'y', 'p', 'l', 't', 'a', 'v', 'k', 'r', 'e', 'z', 'g', 'k', 's', 'h', 'u', 'b', 'x', 'n', 'c', 'd', 'i', 'j', 'f', 'q', 'o', 'w']

