from app.display import (
    show_title,
    show_notes,
    show_average,
    show_hot_cities,
    show_message,
)
from app.storage import load_notes, save_notes
from app.weather_service import (
    add_note,
    get_average_temperature,
    get_hot_cities,
)


def main():
    notes = load_notes()

    while True:
        show_title()
        show_notes(notes)

        print("\nMenu :")
        print("1. Ajouter une note météo")
        print("2. Afficher la température moyenne")
        print("3. Afficher les villes chaudes")
        print("4. Quitter")

        choice = input("Votre choix : ").strip()

        if choice == "1":
            city = input("Ville : ").strip()
            try:
                temperature = float(input("Température : ").strip())
            except ValueError:
                show_message("Température invalide.")
                continue

            comment = input("Commentaire : ").strip()
            add_note(notes, city, temperature, comment)
            save_notes(notes)
            show_message("Note ajoutée avec succès.")

        elif choice == "2":
            avg = get_average_temperature(notes)
            show_average(avg)

        elif choice == "3":
            hot_cities = get_hot_cities(notes)
            show_hot_cities(hot_cities)

        elif choice == "4":
            show_message("Au revoir !")
            break

        else:
            show_message("Choix invalide.")


if __name__ == "__main__":
    main()
