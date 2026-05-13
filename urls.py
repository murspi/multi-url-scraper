BASE_URL = "https://en.wikipedia.org/api/rest_v1/page/summary/{}"

ARTICLE_TITLES = [
    "Python_(programming_language)", "JavaScript", "Linux",
    "World_War_II", "Moon_landing", "Black_hole", "DNA",
    "Quantum_mechanics", "Theory_of_relativity", "Isaac_Newton",
    "Marie_Curie", "Alan_Turing", "Ada_Lovelace", "Tim_Berners-Lee",
    "Elon_Musk", "Nikola_Tesla", "Albert_Einstein", "Charles_Darwin",
    "Leonardo_da_Vinci", "Galileo_Galilei", "Socrates", "Aristotle",
    "Plato", "Julius_Caesar", "Cleopatra", "Napoleon",
    "Alexander_the_Great", "Genghis_Khan", "Attila", "Joan_of_Arc",
    "Artificial_intelligence", "Machine_learning", "Deep_learning",
    "Neural_network", "Internet", "Computer", "Smartphone",
    "Electric_vehicle", "Climate_change", "Evolution",
    "Big_Bang", "Solar_system", "Mars", "Jupiter", "Saturn",
    "Milky_Way", "Andromeda_Galaxy", "Hubble_Space_Telescope",
    "International_Space_Station", "SpaceX"
]

URLS = [BASE_URL.format(title) for title in ARTICLE_TITLES]