# TODO: Add way to check input for invalid numbers (including negative numbers)


def encoder(input):
    if input == 0:
        return "A"

    output = []

    while input > 0:
        remainder = input % 26
        output.append(chr(remainder + 65))
        input //= 26

    return "".join(reversed(output))


print(encoder(2003))
