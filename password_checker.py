import string

# A small list of very common passwords to warn about
COMMON_PASSWORDS = {
    "password", "123456", "123456789", "qwerty", "letmein",
    "admin", "welcome", "iloveyou", "abc123", "111111",
}

def check_password_strength(password: str) -> tuple[int, list[str]]:
    """
    Check how strong a password is.

    Returns:
        score (int): Number from 0 to 5 based on how strong we think it is.
        feedback (list[str]): Suggestions to make it better.
    """
    score = 0
    feedback = []

    # Rule 1: length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Make your password at least 12 characters long.")

    # Rule 2: upper & lower case letters
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    if has_upper and has_lower:
        score += 1
    else:
        feedback.append("Use a mix of UPPERCASE and lowercase letters.")

    # Rule 3: digits
    has_digit = any(c.isdigit() for c in password)
    if has_digit:
        score += 1
    else:
        feedback.append("Add at least one number (0–9).")

    # Rule 4: symbols
    symbols = set(string.punctuation)
    has_symbol = any(c in symbols for c in password)
    if has_symbol:
        score += 1
    else:
        feedback.append("Add at least one symbol, like !, ?, @, #, etc.")

    # Rule 5: common password check
    if password.lower() in COMMON_PASSWORDS:
        feedback.append("This is a very common password. Choose something more unique.")
        # If it's a common password, we punish the score heavily
        score = 0

    return score, feedback


def get_strength_label(score: int) -> str:
    """
    Turn the numeric score into a human-readable label.
    """
    if score <= 1:
        return "Very Weak"
    elif score == 2:
        return "Weak"
    elif score == 3:
        return "Medium"
    elif score == 4:
        return "Strong"
    else:  # 5+
        return "Very Strong"


def main():
    print("=== Password Strength Checker ===")
    print("This tool does NOT save your password. It only checks it locally.")
    print()

    while True:
        password = input("Enter a password to check (or just press Enter to quit): ")
        if password == "":
            print("Goodbye!")
            break

        score, feedback = check_password_strength(password)
        label = get_strength_label(score)
        print(f"\nResult: {label} (score: {score}/5)")

        if feedback:
            print("Suggestions to improve your password:")
            for tip in feedback:
                print(f"- {tip}")
        else:
            print("Nice! Your password looks strong based on these basic rules.")

        print("\n" + "-" * 40 + "\n")


# This makes sure main() runs only when we execute this file directly
if __name__ == "__main__":
    main()
