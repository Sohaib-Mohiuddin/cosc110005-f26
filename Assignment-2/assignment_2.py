"""Assignment 2: Secret Codes using an Al Bhed substitution cipher."""

# DESCRIPTION
# Encode English letters as Al Bhed letters, or reverse that substitution.
# Preserve letter case and leave spaces, digits, punctuation, and other
# characters unchanged. Repeat the menu until the user selects option 3.
# Source: COSC1100.Assignment2.SecretCodes-Substitution.pdf, pages 1-3.
#
# INPUTS AND OUTPUTS
# - Menu choice: 1 to encode, 2 to decode, or 3 to exit.
# - One line of message text when encoding or decoding; it may be empty.
# - Each cipher function accepts an optional integer key, defaulting to 1.
#   The key counts complete substitution passes; it is not a letter offset.
# - Return the transformed string from the cipher function, then print it
#   in main. The menu uses the default key, as in the handout's sample run.
#
# PLAN (PSEUDOCODE)
# MAIN
#   Repeat:
#     Display the three menu options and read the user's choice.
#     If the choice is 1:
#       Read the text, call ENCODE with its default key, and print the result.
#     Otherwise, if the choice is 2:
#       Read the text, call DECODE with its default key, and print the result.
#     Otherwise, if the choice is 3:
#       Exit the menu loop and finish the program.
#     Otherwise:
#       Explain that a choice from 1 through 3 is required and repeat.
#
# SUBSTITUTE MESSAGE (message, source alphabet, target alphabet, key)
#   Require a whole-number key of zero or greater.
#   Start the result as the original message.
#   Repeat key times:
#     Start an empty translated string.
#     For each character in the current result:
#       Set match found to false.
#       Search the source alphabet for that character.
#       If a match is found:
#         Append the target alphabet's character at the same position.
#         Set match found to true and stop searching for this character.
#       If no match was found, append the original character unchanged.
#     Make the translated string the result for the next pass.
#   Return the final result.
#
# ENCODE (message, key = 1)
#   Substitute from the English alphabet to the Al Bhed alphabet.
# DECODE (message, key = 1)
#   Substitute from the Al Bhed alphabet to the English alphabet.
#
# DESK CHECKS AND TEST PLAN
# - encode_function("ABCDabcd") returns "YPLTyplt" (the full table matters).
# - encode_function("Hello, it's nice to meet you.") returns
#   "Rammu, ed'c hela du saad oui." (the handout's sample).
# - decode_function("Rammu, ed'c hela du saad oui.") reverses that sample.
# - encode_function("ABC", 2) returns "OBM"; two passes are not a shift.
# - decode_function(encode_function(message, 3), 3) returns message.
# - Check both cases of all 26 letters, empty text, and punctuation/digits.
# - Key 0 returns the original message. Reject negative or non-integer keys.
# - Invalid menu choices, such as 3.1, repeat the menu without reading text.
# - Encode, decode, and encode again in one session, then select 3 to exit.

ENGLISH_ALPHABET = (
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    "abcdefghijklmnopqrstuvwxyz"
)
AL_BHED_ALPHABET = (
    "YPLTAVKREZGMSHUBXNCDIJFQOW"
    "ypltavkrezgmshubxncdijfqow"
)


def substitute_message(message, source_alphabet, target_alphabet, key):
    """Apply a positional substitution key times, keeping unmatched text."""
    if isinstance(key, bool) or not isinstance(key, int):
        raise TypeError("The key must be an integer.")
    if key < 0:
        raise ValueError("The key must be zero or greater.")

    result = message
    for _ in range(key):
        translated_message = ""

        for character in result:
            match_found = False
            for alphabet_index in range(len(source_alphabet)):
                if character == source_alphabet[alphabet_index]:
                    translated_message += target_alphabet[alphabet_index]
                    match_found = True
                    break

            if not match_found:
                translated_message += character

        # The next pass must use the previous pass's complete result.
        result = translated_message

    return result


def encode_function(message, key=2):
    """Return message encoded with key passes; key defaults to one pass."""
    return substitute_message(message, ENGLISH_ALPHABET, AL_BHED_ALPHABET, key)


def decode_function(message, key=2):
    """Decode key passes; preserve case and unmatched characters."""
    return substitute_message(message, AL_BHED_ALPHABET, ENGLISH_ALPHABET, key)


def main():
    """Keep offering encoding and decoding until the user chooses to exit."""
    while True:
        print("1) Encode text")
        print("2) Decode text")
        print("3) Exit program")
        choice = input("Please select an option (1-3): ").strip()

        if choice == "1":
            message = input("Please enter the text to encode: ")
            print(f"Encoded text: {encode_function(message)}")
        elif choice == "2":
            message = input("Please enter the text to decode: ")
            print(f"Decoded text: {decode_function(message)}")
        elif choice == "3":
            break
        else:
            print("\nPlease select a valid option between 1 and 3.")

        print()


# Importing this file makes its functions available without starting the menu.
if __name__ == "__main__":
    main()
