import sys
import random
import pyfiglet

def main():
    # Create a Figlet object (a "drawing machine")
    figlet = pyfiglet.Figlet()

    # Case I: nenhum argumento → fonte aleatória
    if len(sys.argv) == 1:
        font = random.choice(figlet.getFonts())

    # Case II: Two arguments → Needed to be -f or --font
    elif len(sys.argv) == 3 and sys.argv[1] in ["-f", "--font"]:
        font = sys.argv[2]
        # Verify if the font exists
        if font not in figlet.getFonts():
            sys.exit("Invalid usage")
    else:
        sys.exit("Invalid usage")

    # Asking a text to user
    text = input("Input: ")

    # Configure a font setted by user
    figlet.setFont(font=font)

    # Shows the text in ASCII art
    print(figlet.renderText(text))

if __name__ == "__main__":
    main()

#U+06de