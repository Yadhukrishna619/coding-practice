
import re
import getpass


COMMON_PASSWORDS = {
    "password",
    "password123",
    "12345678",
    "qwerty123",
    "admin123",
    "iloveyou",
    "welcome123"
}


def analyze_password(password):
    checks = {
        "At least 12 characters": len(password) >= 12,
        "Contains uppercase letters": bool(re.search(r"[A-Z]", password)),
        "Contains lowercase letters": bool(re.search(r"[a-z]", password)),
        "Contains numbers": bool(re.search(r"[0-9]", password)),
        "Contains special characters": bool(
            re.search(r"[^A-Za-z0-9]", password)
        )
    }

    score = sum(checks.values())

    print("\n========== PASSWORD ANALYSIS ==========")

    for description, passed in checks.items():
        status = "PASS" if passed else "FAIL"
        print(f"{description:<32} : {status}")

    if password.lower() in COMMON_PASSWORDS:
        strength = "VERY WEAK"
        print("\nWarning: This is a commonly used password.")

    elif len(password) < 8:
        strength = "VERY WEAK"

    elif score <= 2:
        strength = "WEAK"

    elif score <= 3:
        strength = "MODERATE"

    elif score == 4:
        strength = "STRONG"

    else:
        strength = "VERY STRONG"

    print("\n---------------------------------------")
    print(f"Strength Score : {score}/5")
    print(f"Password Rating: {strength}")
    print("---------------------------------------")

    if score < 5 or len(password) < 12:
        print("\nSuggestions:")

        if len(password) < 12:
            print("- Use at least 12 characters.")

        if not checks["Contains uppercase letters"]:
            print("- Add uppercase letters.")

        if not checks["Contains lowercase letters"]:
            print("- Add lowercase letters.")

        if not checks["Contains numbers"]:
            print("- Include numbers.")

        if not checks["Contains special characters"]:
            print("- Include special characters.")

    else:
        print("\nGood! Your password meets all five checks.")

    print("\n=======================================")


def main():
    print("=======================================")
    print("       PASSWORD STRENGTH ANALYZER")
    print("=======================================")

    password = getpass.getpass("Enter a test password: ")

    if not password:
        print("Password cannot be empty.")
        return

    analyze_password(password)


if __name__ == "__main__":
    main()
