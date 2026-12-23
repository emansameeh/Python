#!/usr/bin/env python3

def find_the_redheads(family):
    red_names = filter(lambda name: family[name] == "red", family)
    return list(red_names)


dupont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

print(find_the_redheads(dupont_family))
