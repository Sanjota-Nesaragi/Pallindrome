# palindrome_check.py
def is_palindrome(s):
    return s == s[::-1]

def main():
    user_input = input("Enter a string: ")

    if len(user_input) < 4:
        print("String length should be more than four")
        return

    if is_palindrome(user_input):
        print(f"'{user_input}' is a palindrome.")
    else:
        print(f"'{user_input}' is NOT a palindrome.")

if __name__ == "__main__":
    main()
