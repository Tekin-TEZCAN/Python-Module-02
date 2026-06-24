#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_different_errors.py                              :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:24:58 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:25:01 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        1/0
    elif operation_number == 2:
        open("garden.txt", "r")
    elif operation_number == 3:
        "1" + 1
    else:
        1


def test_error_types() -> None:
    try:
        print("Testing operation 0...")
        garden_operations(0)
    except ValueError as ve:
        print(f"Caught ValueError: {ve}")
    try:
        print("Testing operation 1...")
        garden_operations(1)
    except ZeroDivisionError as zde:
        print(f"Caught ZeroDivisionError: {zde}")
    try:
        print("Testing operation 2...")
        garden_operations(2)
    except FileNotFoundError as fnfe:
        print(f"Caught FileNotFoundError: {fnfe}")
    try:
        print("Testing operation 3...")
        garden_operations(3)
    except TypeError as te:
        print(f"Caught TypeError: {te}")
    try:
        print("Testing operation 4...")
        garden_operations(4)
        print("Operation completed successfully")
    except Exception:
        pass


def main() -> None:
    print("=== Garden Error Types Demo ===")
    test_error_types()
    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    main()
