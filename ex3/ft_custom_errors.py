#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_custom_errors.py                                 :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:25:03 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:33:45 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


class GardenError(Exception):
    def __init__(self, message: str = "Caught GardenError: "):
        self.message = message


class PlantError(GardenError):
    def __init__(self, message: str = "Caught PlantError: "):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Caught WaterError: "):
        super().__init__(message)


def main() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()
    print("Testing PlantError...")
    is_wilting: bool = True
    try:
        if is_wilting:
            raise PlantError
    except PlantError as pe:
        print(f"{pe.message}The tomato plant is wilting!")
    print()
    print("Testing WaterError...")
    water_in_tank: float = 50
    try:
        if water_in_tank < 100:
            raise WaterError
    except WaterError as we:
        print(f"{we.message}Not enough water in the tank!")
    print()
    print("Testing catching all garden errors...")
    try:
        if is_wilting:
            raise GardenError
    except GardenError as ge:
        print(f"{ge.message}The tomato plant is wilting!")
    try:
        if water_in_tank < 100:
            raise GardenError
    except GardenError as ge:
        print(f"{ge.message}Not enough water in the tank!")
    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    main()
