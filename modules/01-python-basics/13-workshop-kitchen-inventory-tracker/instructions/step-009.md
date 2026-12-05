# Step 9

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-kitchen-inventory-tracker/step-9) · [Completed code](../steps/step-009.py)

# Lesson

If the `if` condition evaluates to `False` (meaning you *do* have enough eggs), the function will skip the `if` block and continue running the rest of the code.

Now you need to process your data and return a new computed value. 

Outside of your `if` block (at the same indentation level as the `if` keyword), use a `print()` call and an f-string to print `f'{eggs_to_use} egg(s) used out of {available_eggs} available.'`.

Then, on the next line, `return` the remaining number of eggs by subtracting `eggs_to_use` from `available_eggs`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-kitchen-inventory-tracker/6a3e6c0eb5d050ce07781709.md).
