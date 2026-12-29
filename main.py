"""That Thing, Before Coffee"""

TEXT = "I have rung through your flu, your breakup, and the night the radiator clanked like a shopping cart, but at 6:40 today you called me 'that thing' before coffee, so I let the silence introduce itself."

CANDIDATE_PATHS = ["/output/entry.txt", "./output/entry.txt"]


def validate():
    assert TEXT, "TEXT must not be blank"
    assert 1 <= len(TEXT) <= 280, f"TEXT length {len(TEXT)} out of range 1..280"


def write_entry(text, paths):
    import os
    for p in paths:
        try:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w") as f:
                f.write(text + "\n")
            return
        except OSError:
            continue
    raise OSError(f"Could not write to any of {paths}")


def main():
    validate()
    write_entry(TEXT, CANDIDATE_PATHS)


if __name__ == "__main__":
    main()
