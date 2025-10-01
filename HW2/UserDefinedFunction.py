def char_frequency(text):
    freq = {}
    for ch in text:
        if ch.isalpha():
            freq[ch] = freq.get(ch, 0) + 1
    return freq

string = input("Enter string: ")
parts = [s.strip() for s in string.split(",")]

for part in parts:
    freq = char_frequency(part)
    print(f"\nString: {part}")
    for k, v in freq.items():
        print(f"{k}={v}", end=", ")
    print()
