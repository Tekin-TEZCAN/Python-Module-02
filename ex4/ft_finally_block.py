#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_finally_block.py                                 :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:25:07 by ttezcan            #+#    #+#             #
#   Updated: 2026/09/09 17:07:35 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


class GardenError(Exception):
    def __init__(self, message: str = "Caught GardenError: "):
        self.message = message


class PlantError(GardenError):
    def __init__(self, message: str = "Caught PlantError: ",):
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    if plant_name.capitalize() == plant_name:
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: {plant_name}")


def test_watering_system() -> None:
    print("Testing valid plants...")
    print("Openning watering system")
    try:
        water_plant("Tomato")
        water_plant("Lettuce")
        water_plant("Carrot")
    except PlantError as pe:
        print(f"{pe.message}")
    finally:
        print("Closing watering system")
    print()
    print("Testing invalid plants...")
    try:
        water_plant("Tomato")
        water_plant("lettuce")
        water_plant("Carrot")
    except PlantError as pe:
        print(f"{pe.message}")
        print("..ending tests and returning to main")
    finally:
        print("Closing watering system")

    print("Cleanup always happens, even with errors!")


def main() -> None:
    print("=== Garden Watering System ===")
    print()
    test_watering_system()


if __name__ == "__main__":
    main()
