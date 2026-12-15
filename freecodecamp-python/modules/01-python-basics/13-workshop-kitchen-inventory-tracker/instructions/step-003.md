# Step 3

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-kitchen-inventory-tracker/step-3) · [Completed code](../steps/step-003.py)

# Lesson

Functions have their own local scope. This means variables created inside a function are like ingredients kept in that kitchen's pantry: they can only be accessed inside that specific function.

However, functions are not completely isolated. They can read global variables defined outside their scope. They can use those variables to perform calculations, make decisions, or create new local variables.

Inside your `check_kitchen_stock` function, replace the `pass` keyword with a new variable named `total_items` and assign it the sum of `available_eggs`, `available_flour`, and `available_sugar`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-kitchen-inventory-tracker/6a3e524fc3394ef52ed5b797.md).
