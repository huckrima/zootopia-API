from html import escape
from pathlib import Path
import data_fetcher

BASE_DIR = Path(__file__).resolve().parent


def serialize_animal(animal_obj):
    name = escape(str(animal_obj.get("name") or "Unknown"))
    characteristics = animal_obj.get("characteristics") or {}
    taxonomy = animal_obj.get("taxonomy") or {}
    locations = animal_obj.get("locations") or []
    diet = escape(str(characteristics.get("diet") or "Unknown"))
    location = escape(str(locations[0] if locations else "Unknown"))
    animal_type = escape(str(taxonomy.get("class") or "Unknown"))
    return (
        f'<li class="cards__item"><h2 class="card__title">{name}</h2>'
        f'<div class="card__text">Diet: {diet}<br>Location: {location}<br>'
        f'Type: {animal_type}</div></li>'
    )


def main():
    name = input("Enter a name of an animal: ").strip()
    try:
        animals_data = data_fetcher.fetch_animal_data(name)
        if not animals_data:
            animals_info = f"<h2>No results for '{escape(name)}'.</h2>"
        else:
            animals_info = "".join(serialize_animal(animal) for animal in animals_data)
    except RuntimeError as error:
        animals_info = f"<h2>{escape(str(error))}</h2>"
    template = (BASE_DIR / "animals_template.html").read_text(encoding="utf-8")
    new_html = template.replace("__REPLACE_ANIMALS_INFO__", animals_info)
    (BASE_DIR / "animals.html").write_text(new_html, encoding="utf-8")
    print("Website was successfully generated to the file animals.html.")


if __name__ == "__main__":
    main()
