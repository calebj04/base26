def decoder(input):
    output = 0
    length = len(input)

    for i in range(length):
        output += (26 ** (length - i - 1)) * (ord(input.upper()[i]) - 65)

    return output


print(decoder("Caleb"))
