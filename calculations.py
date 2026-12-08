
SPEED_OF_LIGHT = 299792.458  # km/s
AU_TO_KM = 149597870.7

def calculate_distance(au):
    return au * AU_TO_KM

def calculate_light_time(distance_km):
    return distance_km / SPEED_OF_LIGHT

def calculate_wavelength(frequency):
    return SPEED_OF_LIGHT * 1000 / frequency

def calculate_radar_distance(round_trip_seconds):
    return SPEED_OF_LIGHT * round_trip_seconds / 2

def format_distance(distance):
    return f"{distance:,.2f} km"
