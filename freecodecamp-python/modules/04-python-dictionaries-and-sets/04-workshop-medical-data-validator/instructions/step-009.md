# Step 9

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-9) · [Completed code](../steps/step-009.py)

# Lesson

You are checking if the data passed to your function is a list or a tuple. You still need to ensure that each item in the sequence is a dictionary.

Inside your `for` loop, if the item in `dictionary` is not an instance of `dict`, print `Invalid format: expected a dictionary at position <index>.` (where `<index>` should be replaced by the current index) and set `is_invalid` to `True`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/6849311be42a0431b8e59109.md).
