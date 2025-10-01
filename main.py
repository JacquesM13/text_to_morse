morse_translator = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '1': '.----', '2': '..---', '3': '...--', '4': '....-', '5': '.....',
    '6': '-....', '7': '--...', '8': '---..', '9': '----.', '0': '-----',
    ' ': '   ', ',': '--..--', '.': '.-.-.-', '?': '..--..', "'": '.----.'}

def to_morse(text):
    return ' '.join(morse_translator.get(ch, '?') for ch in text.upper())

while True:
    user_input = input('Enter the string to convert to Morse Code (type "quit" to exit): ')
    if user_input.lower() == 'quit':
        break
    print(to_morse(user_input))
