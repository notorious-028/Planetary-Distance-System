
from astroquery.jplhorizons import Horizons
from datetime import date

PLANETS = {
    "Mercury": "199",
    "Venus": "299",
    "Mars": "499",
    "Jupiter": "599",
    "Saturn": "699",
    "Uranus": "799",
    "Neptune": "899"
}

def get_planet_distance(planet):
    if planet not in PLANETS:
        raise ValueError("Unknown planet")

    obj = Horizons(
        id=PLANETS[planet],
        location="500@399",
        epochs=date.today().isoformat()
    )

    data = obj.ephemerides()

    return float(data["delta"][0])
