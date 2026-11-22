# PAR coordinates (longitude, latitude)
PAR_COORDS = [
    (115, 5),
    (115, 15),
    (120, 21),
    (120, 25),
    (135, 25),
    (135, 5)
]

TCAD_COORDS = [
    (114, 4),
    (114, 27),
    (145, 27),
    (145, 4)
]

TCID_COORDS = [
    (110, 0),
    (110, 27),
    (155, 27),
    (155, 0)
]


NATURE = {
    "TS": "Tropical",
    "ET": "Extra-tropical",
    "SS": "Sub-tropical",
    "DS": "Disturbance",
    "MX": "Mixed",
    "NR": "Not Reported"
}

TROPICAL_DEPRESSION_WIND = 34
TROPICAL_STORM_WIND = 47
SEVERE_TROPICAL_STORM_WIND = 63
TYPHOON_WIND = 99
SUPER_TYPHOON_WIND = 100

def get_classification(wind):
    match wind:
        case float() if wind >= SUPER_TYPHOON_WIND:
            return "Super Typhoon"
        case float() if wind >= TYPHOON_WIND:
            return "Typhoon"
        case float() if wind >= SEVERE_TROPICAL_STORM_WIND:
            return "Severe Tropical Storm"
        case float() if wind >= TROPICAL_STORM_WIND:
            return "Tropical Storm"
        case _:
            return "Tropical Depression"