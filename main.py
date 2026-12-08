
from nasa_data import PLANETS, get_planet_distance
from calculations import (
    calculate_distance,
    calculate_light_time,
    calculate_wavelength,
    format_distance
)
import simulation

print("\n======================================")
print("      PLANETARY DISTANCE SYSTEM")
print("======================================")

print("\nAvailable planets:")

for index, planet in enumerate(PLANETS, 1):
    print(f"{index}. {planet}")

planet = input("\nSelect a planet: ").strip().title()

if planet not in PLANETS:
    print("Invalid planet selection!")

else:
    try:
        print("\nConnecting to NASA JPL Horizons...")

        distance_au = get_planet_distance(planet)

        distance_km = calculate_distance(distance_au)

        light_time = calculate_light_time(distance_km)

        frequency = 8.4e9
        wavelength = calculate_wavelength(frequency)

        print("\n========== SCIENTIFIC RESULTS ==========")

        print(f"Target planet: {planet}")

        print(f"Distance: {format_distance(distance_km)}")

        print(f"Distance in AU: {distance_au:.6f}")

        print(f"One-way light time: {light_time:.2f} seconds")

        print(f"One-way light time: {light_time / 60:.2f} minutes")

        print(f"Signal frequency: {frequency / 1e9:.2f} GHz")

        print(f"Signal wavelength: {wavelength * 100:.4f} cm")

        radar_time = 2 * light_time

        print(f"Simulated radar round-trip time: {radar_time:.2f} seconds")

        print("========================================")

        print("\nStarting planetary simulation...")

        input("Press ENTER to open the simulation...")

        simulation

    except Exception as error:
        print("\nError retrieving planetary data:", error)
input("Press ENTER to open the simulation...")

import simulation