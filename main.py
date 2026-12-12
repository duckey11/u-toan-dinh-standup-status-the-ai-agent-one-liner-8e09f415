import os

SENTENCE = "Shipped Maya's auto-close for 214 tickets; Working on the reopen loop; Blocked because every 'thank you!' politely reopens it, so gratitude is now our downtime."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
