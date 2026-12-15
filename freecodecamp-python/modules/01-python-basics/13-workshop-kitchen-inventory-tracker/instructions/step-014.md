# Step 14

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-kitchen-inventory-tracker/step-14) · [Completed code](../steps/step-014.py)

# Lesson

The earlier call to `use_eggs` returned the remaining number of eggs, but you did not assign that result to a variable. This time, you will use the returned value to update the local egg count in `make_fried_egg`.

To actually update your inventory, you need to capture that returned value by assigning it to a variable.

Inside your `make_fried_egg` function, use an `if/else` statement to check the `has_enough_eggs` variable. 

- If `has_enough_eggs` is `True`, reassign your `available_eggs` variable to the result of `use_eggs(available_eggs, 1)` and print the message `Made a fried egg. Yummy!`.

- Otherwise, within an `else` block, print the message `Could not make a fried egg. Not enough eggs!`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-kitchen-inventory-tracker/6a3e73eabddd614f91cc235a.md).
