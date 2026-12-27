# TODO: Add way to check input for invalid numbers (including negative numbers)
# TODO: Find a way to eleminate the use of the alphabet variable


def encoder(input):
    if input == 0:
        return "A"

    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    output = []

    while input > 0:
        remainder = input % 26
        output.append(alphabet[remainder])
        input //= 26

    return "".join(reversed(output))


print(encoder(2004))
