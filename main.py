import requests

url = "https://restcountries.com/v3.1/all?fields=name,borders,languages,population,continents"
odgovor = requests.get(url)
drzave = odgovor.json()

# 1: Poišči državo z največ sosedi (borders)
# Namig: Nekatere države so otoki in nimajo ključa "borders"!
max_borders=0
max_bord_drzava=""
for i in drzave:
    bord=len(i.get("borders", []))
    name=i["name"]["common"]

    if bord>max_borders:
        max_borders=bord
        max_bord_drzava=name
print(max_borders, max_bord_drzava)
     
# 2: Poišči države kjer govorijo največ jezikov (languages)
# Namig: Nekatere države nimajo ključa "languages"
max_jeziki=0
max_jeziki_drzava=""
for i in drzave:
    jeziki=len(i.get("languages", []))
    name=i["name"]["common"]

    if jeziki>max_jeziki:
        max_jeziki=jeziki
        max_jeziki_drzava=name
print(max_jeziki_drzava, max_jeziki)

# 3: Izračunaj povprečno število prebivalcev (population) po celinah (continents)
# Namig: Vedno preveri, če je population večji od 0

# 4: Poišči državo z največ časovnimi pasovi (timezones)
# Namig: Vsaka država ima vsaj en timezone

# 5: Izpiši vse države, ki imajo v imenu presledek
# Namig: Uporabi ["name"]["common"] za ime države

# 6: Izpiši število držav, ki imajo za uradni jezik angleščino

# 7: V katerem časovnem pasu (timezone) je največ držav?
# Namig: Ena država ima lahko več timezone-ov

# 8: Katera črka se največkrat pojavi kot prva črka v imenu države?
# Namig: Za ime uporabi ["name"]["common"].lower()

# 9: Katera država ima najdaljše ime?

# 10: Izračunaj še eno statistiko po želji.