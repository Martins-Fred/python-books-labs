# Step 10

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-bill-splitter/step-10) · [Completed code](../steps/step-010.py)

# Lesson

Notice that `each_pays` was printed as `62.1` instead of `62.10`. That's because `round()` returns a float, and Python doesn't print trailing zeros for floats.

This is where number formatting helps. `round()` gives you a number you can keep calculating with, and the `:.2f` format specifier controls how that number is displayed.

Update your last `print()` call so it uses an f-string to display `Each person pays:` followed by a space and `each_pays` formatted to two decimal places.

With that, the bill splitter workshop is complete.

## Code source

Published solution. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-bill-splitter/6af1d002ed64a4a8bc414b55.md).
