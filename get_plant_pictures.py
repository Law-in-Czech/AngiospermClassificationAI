import os
import random
import requests
from pyinaturalist import get_taxa

# get_taxa gets giant dictionary who's contents are: total_results(int), page(int), per_page(int), results (list of dictionaries)
# The results list is the number of results that match the taxa you searched
# IE you can get an array of a large number of members of a family, or you can get only a single length array for specific entry.
# the dictionary within results: https://pyinaturalist.readthedocs.io/en/stable/modules/pyinaturalist.models.Taxon.html

def get_family_photos(family_name, num_photos, directory):
    family_id = get_taxa(q=family_name, rank="family")["results"][0]["id"]

    species_array = get_taxa(taxon_id=family_id,rank="species", is_active=True, per_page=9001, page=1)["results"]
    species_array = [s for s in species_array if s.get("default_photo")] # filters out species without default photos (for high quality and correct identifications)
    random_species = random.sample(species_array, k=num_photos)

    for rs in random_species:
        name = rs["name"].replace(" ", "_")
        url = rs["default_photo"]["medium_url"]
        img = requests.get(url).content
        filepath = os.path.join(directory, f"{name}.jpg")

        with open(filepath, "wb") as file:
            file.write(img)
        print(rs["name"], "added to directory")


get_family_photos("Fabaceae", 50, "/home/jumeys/AngiospermClassificationAI/Angiosperms/train/Fabaceae")
get_family_photos("Asteraceae", 50, "/home/jumeys/AngiospermClassificationAI/Angiosperms/train/Asteraceae")
get_family_photos("Orchidaceae", 50, "/home/jumeys/AngiospermClassificationAI/Angiosperms/train/Orchidaceae")
get_family_photos("Poaceae", 50, "/home/jumeys/AngiospermClassificationAI/Angiosperms/train/Poaceae")
get_family_photos("Rubiaceae", 50, "/home/jumeys/AngiospermClassificationAI/Angiosperms/train/Rubiaceae")

get_family_photos("Fabaceae", 8, "/home/jumeys/AngiospermClassificationAI/Angiosperms/val/Fabaceae")
get_family_photos("Asteraceae", 8, "/home/jumeys/AngiospermClassificationAI/Angiosperms/val/Asteraceae")
get_family_photos("Orchidaceae", 8, "/home/jumeys/AngiospermClassificationAI/Angiosperms/val/Orchidaceae")
get_family_photos("Poaceae", 8, "/home/jumeys/AngiospermClassificationAI/Angiosperms/val/Poaceae")
get_family_photos("Rubiaceae", 8, "/home/jumeys/AngiospermClassificationAI/Angiosperms/val/Rubiaceae")

get_family_photos("Fabaceae", 7, "/home/jumeys/AngiospermClassificationAI/Angiosperms/test/Fabaceae")
get_family_photos("Asteraceae", 7, "/home/jumeys/AngiospermClassificationAI/Angiosperms/test/Asteraceae")
get_family_photos("Orchidaceae", 7, "/home/jumeys/AngiospermClassificationAI/Angiosperms/test/Orchidaceae")
get_family_photos("Poaceae", 7, "/home/jumeys/AngiospermClassificationAI/Angiosperms/test/Poaceae")
get_family_photos("Rubiaceae", 7, "/home/jumeys/AngiospermClassificationAI/Angiosperms/test/Rubiaceae")