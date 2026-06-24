#!/usr/bin/env python2
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_first_exception.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:24:49 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:24:51 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    temp_int: int = int(temp_str)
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

    print("All tests completed - program didn't crash!")


def main() -> None:
    print("=== Garden Temperature ===")
    print()
    test_temperature()


if __name__ == "__main__":
    main()
