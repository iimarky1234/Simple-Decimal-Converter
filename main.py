import argparse

def CONVERT(NUM: int,OPTION: int) -> str:
    RESULT = '' 
    OPTIONS = {0 :"Binary", 1:"Octal", 2:"Hexadecimal"}
    DIVISOR = {0 : 2, 1 : 8, 2 : 16}
    HEX_ALPHABET = {10:'A', 11:'B', 12:'C', 13:'D', 14:'E', 15:'F'}
    while (NUM > 0):
        REMAINDER = NUM % DIVISOR[OPTION]
        CHECK_OPTION = HEX_ALPHABET[REMAINDER] if (REMAINDER >=10 and OPTION == 2) else str(REMAINDER) #Check for HEX
        RESULT = CHECK_OPTION + RESULT
        NUM //= DIVISOR[OPTION]
    return f"{OPTIONS[OPTION]}: {RESULT}"

parser = argparse.ArgumentParser(
                    prog='convert',
                    description='This script converts decimal number to binary, octal and hexadecimal',
                    )
parser.add_argument('decimal', help = "Enter a decimal number you want to convert")       
parser.add_argument('-o', '--option', help="""0 :"Binary", 1:"Octal", 2:"Hexadecimal" """)
args = parser.parse_args()
print(CONVERT(int(args.decimal), int(args.option)))
