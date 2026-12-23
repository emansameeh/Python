#!/usr/bin/env python3

def famous_births(people):
    sorted_people = sorted(
        people,
        key=lambda person: people[person]["date_of_birth"]
    )

    for person in sorted_people:
        name = people[person]["name"]
        birth = people[person]["date_of_birth"]

        print(f"{name} is a great scientist born in {birth}.")


women_scientists = {
    "ada": {"name": "Ada Lovelace", "date_of_birth": "1815"},
    "cecilia": {"name": "Cecilia Payne", "date_of_birth": "1900"},
    "lise": {"name": "Lise Meitner", "date_of_birth": "1878"},
    "grace": {"name": "Grace Hopper", "date_of_birth": "1906"}
}

famous_births(women_scientists)
