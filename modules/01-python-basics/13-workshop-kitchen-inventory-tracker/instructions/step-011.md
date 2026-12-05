# Step 11

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-kitchen-inventory-tracker/step-11) · [Completed code](../steps/step-011.py)

# Lesson

You just called `use_eggs(available_eggs, 1)`. Recall from the scope lesson that a function's parameters are local variables, and returning a value does not automatically update the global variable passed as an argument. Predict the value of the global `available_eggs` variable after this call.

At the bottom of your code, use the `print()` function to print `available_eggs` and check your prediction.

The output is still `1` because you have not assigned the returned count back to the global variable. In the next few steps, you will use the returned value to update your inventory.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-kitchen-inventory-tracker/6a3e70b94f67d9ee3ecd8486.md).
