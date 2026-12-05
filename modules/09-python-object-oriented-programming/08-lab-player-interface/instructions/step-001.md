# Build a Player Interface

[Website](https://www.freecodecamp.org/learn/python-v9/lab-player-interface/build-a-player-interface) · [Completed code](../solution.py)

# Lesson

**Objective:** Fulfill the user stories below and get all the tests to pass to complete the lab.

**User Stories:**

1. You should define an abstract class named `Player` that inherits from the `abc.ABC` class.
1. The `Player` class should have an `__init__` method that sets:

   - The `moves` attribute to an empty list.
   - The `position` attribute to `(0, 0)`.
   - The `path` attribute to a list containing the initial position.

1. The `Player` class should have a method named `make_move` that:

   - Uses `random.choice` to get a random move from the `moves` attribute (defined in the concrete class).
   - Adds the values from the selected move to the current position and updates the `position` attribute.
   - Appends the new `position` tuple to the `path` attribute.
   - Returns the new `position`.

1. The `Player` class should have an abstract method named `level_up` to be implemented in concrete classes.
1. You should define a `Pawn` class that inherits from the `Player` class.
1. The `Pawn` class should use `super()` to call the parent's `__init__` method and then set the `moves` attribute to a list of tuples representing `x, y` coordinates.
1. Each coordinate tuple should represent a movement of `1` unit in the following directions: up, down, left, right.
1. The `Pawn` class should implement a concrete `level_up` method by adding more moves to the `moves` attribute. The added moves should represent the four diagonal movements (for example, `1` unit down plus `1` unit left).

**Note:** Standard library modules should be imported without using aliases. Tests related to the `Player` class will fail until the `Pawn` class becomes instantiable.

## Code source

Published solution. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/lab-player-interface/68e2c945cc1d8e778152be31.md).
