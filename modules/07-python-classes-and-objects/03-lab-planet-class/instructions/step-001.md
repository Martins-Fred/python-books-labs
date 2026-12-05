# Build a Planet Class

[Website](https://www.freecodecamp.org/learn/python-v9/lab-planet-class/build-a-planet-class) · [Completed code](../solution.py)

# Lesson

**Objective:** Fulfill the user stories below and get all the tests to pass to complete the lab.

**User Stories:**

1. You should create a class named `Planet`.
1. The `Planet` class should have an `__init__` method that:
   - Has four parameters: `self`, `name`, `planet_type`, and `star`.
   - Raises a `TypeError` with the message `name, planet type, and star must be strings` if any of the arguments passed in is not a string type.
   - Raises a `ValueError` with the message `name, planet_type, and star must be non-empty strings` if any of the arguments passed in is an empty string.
   - Assigns the values passed in to the instance attributes `name`, `planet_type`, and `star`.
1. The `Planet` class should have an `orbit` method that returns a string in the format `{name} is orbiting around {star}...`.
1. The `Planet` class should have a `__str__` method that returns a string in the format `Planet: {name} | Type: {planet_type} | Star: {star}`.
1. You should create three instances of the `Planet` class named `planet_1`, `planet_2`, and `planet_3`.
1. You should print each planet object in its own `print()` call to see the `__str__` method output.
1. You should call the `orbit` method on each planet object directly inside its own `print()` call to print the result.

## Code source

Published solution. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/lab-planet-class/68e76b1ce8216249d04df670.md).
