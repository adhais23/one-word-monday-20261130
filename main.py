import os


def pick_word():
    candidates = [
        "Deweekended",
        "Mondanity",
        "Alarmageddon",
        "ReMonday",
        "Coffeeproof",
        "Unpaused",
        "Snoozeloop",
        "Mondazed",
        "BackToReality",
        "Reluctantly",
    ]
    scored = sorted(candidates, key=lambda w: (len(w.split()) != 1, not 1 <= len(w) <= 16))
    best = scored[0]
    if len(best.split()) != 1 or not 1 <= len(best) <= 16:
        raise ValueError("chosen word breaks the gate")
    return best


def main():
    word = pick_word()
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(word)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
