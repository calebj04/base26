# TODO: Add way to check input for invalid numbers (including negative numbers)


def encoder(input):
    # TODO: Find a better way to check for numbers
    input = int(input)

    if input == 0:
        return "A"

    output = []

    while input > 0:
        remainder = input % 26
        output.append(chr(remainder + 65))
        input //= 26

    return "".join(reversed(output))
