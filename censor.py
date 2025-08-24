# phrase_censor.py

def censor_text(text, bad_words):
    """Replace each bad word in text with asterisks."""
    for word in bad_words:
        text = text.replace(word, "*" * len(word))
    return text

def main():
    bad_words = ["bad", "ugly", "boring"]  # you can expand this list

    try:
        phrase = input("Enter a phrase: ").strip()
        if not phrase:
            raise ValueError("Empty input is not allowed.")

        censored = censor_text(phrase, bad_words)

        print("\n🎉 Modified phrase:")
        print(censored)

    except ValueError as ve:
        print(f"Error: {ve}")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
