# Build a Game Character Stats Tracker

[Website](https://www.freecodecamp.org/learn/python-v9/lab-game-character-stats/lab-game-character-stats) · [Completed code](../solution.py)

# Lesson

In this lab, you'll build a game character stats tracker. The program will allow you to create a character with specific attributes, update those attributes, and retrieve the current stats of the character.

**Objective:** Fulfill the user stories below and get all the tests to pass to complete the lab.

**User Stories:**

1. Create a class named `GameCharacter` that represents a game character and manages character stats.
2. The `GameCharacter` class should be initialized with only one caller-supplied argument: the character's name. When instantiated, a new `GameCharacter` object should have the following attributes:
    - `_name` set to the string given at the moment of the instantiation.
    - `_health` set to `100`.
    - `_mana` set to `50`.
    - `_level` set to `1`.
3. Create a `name` property for read-only access to the character's name.
4. For the `health` property:
     - Define a getter that returns the current health.
     - Define a setter that limits health to the range `0`–`100`: store `0` for negative values, `100` for values above `100`, and the given value otherwise.
5. For the `mana` property:
     - Define a getter that returns the current mana.
     - Define a setter that limits mana to the range `0`–`50`: store `0` for negative values, `50` for values above `50`, and the given value otherwise.
6. Create a getter for `level` to return the character's current level.
7. Define a method named `level_up` that takes no caller-supplied arguments and:
    - Increases the character's level by 1.
    - Resets health to `100` and mana to `50` using their corresponding property setters.
    - Prints a message in the form of `<name> leveled up to <level>!` (where `<name>` and `<level>` should be replaced by the character's name and new level, respectively).
8. Define a `__str__` method that returns a formatted string including:
    - The character's name.
    - The character's level.
    - The character's current health.
    - The character's current mana.
   For example, a character named `Kratos`, right after the instantiation, should be represented as the following:

   ```md
   Name: Kratos
   Level: 1
   Health: 100
   Mana: 50
   ```

## Usage Example

```python
hero = GameCharacter('Kratos') # Creates a new character named Kratos
print(hero)  # Displays the character's stats

hero.health -= 30  # Decreases health by 30
hero.mana -= 10    # Decreases mana by 10
print(hero)  # Displays the updated stats

hero.level_up()  # Levels up the character
print(hero)  # Displays the stats after leveling up
```

## Code source

Published solution. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/lab-game-character-stats/68cabc534d2e741f33a3fe1d.md).
