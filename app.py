#!/usr/bin/env python3
"""Sample Python application for multi-runner testing."""

def add_numbers(a, b):
    return a + b

def multiply_numbers(a, b):
    return a * b

def main():
    print("Sample Application")
    print(f"5 + 3 = {add_numbers(5, 3)}")
    print(f"4 * 7 = {multiply_numbers(4, 7)}")
    return True

if __name__ == "__main__":
    main()
