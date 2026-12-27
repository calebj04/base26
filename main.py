from decoder import decoder

# TODO: Find a better way to format printing


def get_mode():
    while True:
        mode = input("Type 'encode' or 'decode': ")
        if mode.lower() in ["decode", "encode"]:
            return mode  # TODO: Find a way to return mode.lower without typing it twice

        print("\nYou have typed an invalid input. Please try again")


def main():
    # TODO: Perhaps explain how base26 works
    print("Welcome to base26!\n")
    print("Please select whether you would like to encode or decode a number.")
    mode = get_mode()

    if mode == "decode":
        print("\nYou have selected " + mode + "\n")
        print("Please type a string to be decoded")
        decode = input("input: ")
        print(f"\n{decode} in base26 is {decoder(decode)}\n")

    if mode == "encode":
        print("\nYou have selected " + mode + "\n")
        print("Please type a number to be encoded")
        encode = input("input: ")
        print(
            f"\nSorry, the encode function has not be defined yet. Here is your number {encode}\n"
        )

    print("Thanks for using my program! Goodbye!")


if __name__ == "__main__":
    main()
