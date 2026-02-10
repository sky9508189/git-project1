notes = []

def add_note(note):
    notes.append(note)
    print("Note added")


def list_notes():
    print(notes[10])

def main():
    add_note("My first note")
    list_notes()

if __name__ == "__main__":
    main()
