notes = []

def add_note(note):
    notes.append(note)
    print("Note added")


def list_notes():
    for i, note in enumerate(notes, start=1):
        print(f"{i}. {note}")

def main():
    add_note("My first note")

if __name__ == "__main__":
    main()
