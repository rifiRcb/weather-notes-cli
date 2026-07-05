from app.weather_service import add_note, get_average_temperature, get_hot_cities, find_note_by_city


def test_add_note_adds_a_new_note():
    notes = []

    note = add_note(notes, "Paris", 22, "Beau temps")

    assert len(notes) == 1
    assert note["city"] == "Paris"
    assert note["temperature"] == 22
    assert note["comment"] == "Beau temps"


def test_get_average_temperature_returns_correct_average():
    notes = [
        {"city": "Paris", "temperature": 20, "comment": "Doux"},
        {"city": "Lyon", "temperature": 30, "comment": "Chaud"},
    ]

    average = get_average_temperature(notes)

    assert average == 25


def test_get_average_temperature_returns_zero_for_empty_list():
    notes = []

    average = get_average_temperature(notes)

    assert average == 0
def test_get_hot_cities():
    notes = [
        {"city": "Paris", "temperature": 20, "comment": "Doux"},
        {"city": "Lyon", "temperature": 30, "comment": "Chaud"},
    ]
    hot_cities=get_hot_cities(notes)
    assert len(hot_cities) == 1
    assert hot_cities[0] == "Paris"

def test_find_note_by_city():
    notes = [
        {"city": "Paris", "temperature": 20, "comment": "Doux"},
    ]

    note = find_note_by_city(notes, "Paris")
    assert len(notes) == 1
    assert note["city"] == "Paris"
    assert note["temperature"] == 20
    assert note["comment"] == "Doux"
