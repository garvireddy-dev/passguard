# PassGuard - checks how strong a password is

import getpass
import math
import os
import re


def check_length(pw):
    if len(pw) >= 12:
        return 2
    elif len(pw) >= 8:
        return 1
    else:
        return 0


def has_lower(pw):
    return any(c.islower() for c in pw)


def has_upper(pw):
    return any(c.isupper() for c in pw)


def has_digit(pw):
    return any(c.isdigit() for c in pw)


def has_symbol(pw):
    return any(not c.isalnum() for c in pw)


def get_entropy(pw):
    # formula: length * log2(pool size)
    pool = 0
    if has_lower(pw):
        pool += 26
    if has_upper(pw):
        pool += 26
    if has_digit(pw):
        pool += 10
    if has_symbol(pw):
        pool += 32

    if pool == 0:
        return 0
    return len(pw) * math.log2(pool)


def load_common():
    # common.txt has to be in the same folder as this file
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, "common.txt")) as f:
        return [line.strip().lower() for line in f if line.strip()]


def has_common_word(pw):
    low = pw.lower()
    return any(word in low for word in load_common())


def has_sequence(pw):
    # looks for 4 characters in a row like qwer or 1234
    rows = ["qwertyuiop", "asdfghjkl", "zxcvbnm",
            "abcdefghijklmnopqrstuvwxyz", "0123456789"]
    low = pw.lower()
    for i in range(len(low) - 3):
        part = low[i:i + 4]
        for row in rows:
            if part in row:
                return True
    return False


def has_repeat(pw):
    # same character 3 times, like aaa
    for i in range(len(pw) - 2):
        if pw[i] == pw[i + 1] == pw[i + 2]:
            return True
    return False


def has_year(pw):
    # any year from 1900 to 2099
    return re.search(r"(19|20)\d\d", pw) is not None


def check_patterns(pw):
    found = []
    if has_common_word(pw):
        found.append("Don't use common words like 'password'")
    if has_sequence(pw):
        found.append("Avoid sequences like qwer or 1234")
    if has_repeat(pw):
        found.append("Don't repeat a character like aaa")
    if has_year(pw):
        found.append("Don't use years")
    return found


def check_password(pw):
    score = check_length(pw)
    tips = []

    if len(pw) < 12:
        tips.append("Use at least 12 characters")

    if has_lower(pw):
        score += 1
    else:
        tips.append("Add at least one lowercase letter")

    if has_upper(pw):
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

    # every bad pattern takes away 2 marks
    patterns = check_patterns(pw)
    score = max(score - 2 * len(patterns), 0)

    return score, tips + patterns


def get_rating(score, length):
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

    score, tips = check_password(pw)

    print("Score:", score, "/ 6")
    print("Strength:", get_rating(score, len(pw)))
    print("Entropy:", round(get_entropy(pw), 1), "bits")

    if tips:
        print("\nHow to make it better:")
        for tip in tips:
            print(" -", tip)


if __name__ == "__main__":
    main()
