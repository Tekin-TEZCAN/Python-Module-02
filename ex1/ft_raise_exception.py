#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_raise_exception.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:24:53 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:24:55 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    temp_int = int(temp_str)
    if temp_int > 40:
        raise ValueError(f"{temp_int}°C is too hot for plants (max 40°C)")
    elif temp_int < 0:
        raise ValueError(f"{temp_int}°C is too cold for plants (min 0°C)")
    return temp_int


def test_temperature() -> None:
    try:
        value: int = input_temperature("25")
        print(f"Temperature is now {value}°C")
        print()
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
        print()
    try:
        value = input_temperature("abc")
        print(f"Temperature is now {value}°C")
        print()
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
        print()
    try:
        value = input_temperature("100")
        print(f"Temperature is now {value}°C")
        print()
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
        print()
    try:
        value = input_temperature("-50")
        print(f"Temperature is now {value}°C")
        print()
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
        print()

    print("All tests completed - program didn't crash!")


def main() -> None:
    print("=== Garden Temperature Checker ===")
    print()
    test_temperature()


if __name__ == "__main__":
    main()
