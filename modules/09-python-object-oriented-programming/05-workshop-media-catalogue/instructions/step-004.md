# Step 4

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-media-catalogue/step-4) · [Completed code](../steps/step-004.py)

# Lesson

In the previous steps, you created a basic movie object. Now, you'll add some validation to make sure that movies cannot be instantiated with invalid attributes.

At the beginning of the `__init__` method, create an `if` statement that checks if the `title` is either empty or contains whitespace only (you can use the `strip` method to build the condition).

If so, raise a `ValueError` with the message `Title cannot be empty`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-media-catalogue/68af274e60e009597dd861e4.md).
