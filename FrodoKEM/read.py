
import string


def extract(line):
    number = ""
    nums = []
    for char in line:
        if char in string.digits or char == '.' or char =='-':
            number += char
        elif char in string.ascii_letters:
            pass
        elif char == ' ':
            if not number == "":
                nums.append(number)
                number = ""

    return nums



def read_results(filename):
    file = open(filename, "r")
    
    keygen = []
    encap = []
    decap = []

    index = 1
    for line in file:
        if index == 8:
            keygen = extract(line)
        elif index == 9:
            encap = extract(line)
        elif index == 10:
            decap = extract(line)
        index+=1
    
    return keygen, encap, decap






