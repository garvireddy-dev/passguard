import getpass

def check_length(pw):

    if len(pw) >=12:
        return 2 
    elif len(pw) >=8:
        return 1
    else:
        return 0

def has_lower(pw):
    return any(c.islower() for c in pw)

def has_upper(pw):
    return any (c.isupper() for c in pw)

def has_digit(pw):
    return any(c.isdigit() for c in pw)

def has_symbol(pw):

    return any(not c.isalnum() for c in pw)

def check_password(pw):
    score = check_length(pw)
    tips = []
    if len(pw) < 12:
        tips.append("Use at least 12 characters")

    if has_lower(pw):
        score += 1
    else:
        tips.append("Add at least one lowercase letter")
    if has_upper (pw):
        score += 1
    else:
        tips.append("Add at least one uppercase letter")

    if has_digit(pw):
        score += 1
    else:
        tips.append("Add at least one number")

    if has_symbol(pw):
        score += 1
    else:
        tips.append("Add at least one symbol")

    return score,tips

def get_rating(score, length):
    # short passwords are weak even if they have all types
    if length < 8 or score <= 3:
        return "Weak"
    elif length >= 12 and score >= 5:
        return "Strong"
    else:
        return "Medium"


def main():
    print("=== PassGuard ===")
    pw = getpass.getpass("Enter password: ")

    if pw == "":
        print("You didn't enter anything")
        return

    score, tips = check_password (pw)
    rating = get_rating(score, len(pw))

    print("Score:", score, "/ 6")
    print("Strength:", rating)

    if tips:
        print("\nHow to make it better:")
        for tip in tips:
            print(" -", tip)


if __name__ == "__main__":
       main()