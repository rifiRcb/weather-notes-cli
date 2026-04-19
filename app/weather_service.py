def add_note(notes, city, temperature, comment):
    note = {"city": city, "temperature": temperature, "comment": comment}
    notes.append(note)
    return note


def get_average_temperature(notes):
    if not notes:
        return 0

    total = sum(note["temperature"] for note in notes)
    return total / len(notes)


def get_hot_cities(notes, threshold=25):
    return [note["city"] for note in notes if note["temperature"] >= threshold]


def find_note_by_city(notes, city):
    for note in notes:
        if note["city"].lower() == city.lower():
            return note
    return None
