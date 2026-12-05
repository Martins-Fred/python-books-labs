# Step 16

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-kitchen-inventory-tracker/step-16) · [Completed code](../steps/step-016.py)

# Lesson

You have updated the local egg count and returned it from `make_fried_egg`. Now, assign the returned value to the global variable to update your inventory.

Remember that function parameters are local variables. When you pass the global `available_eggs` to `make_fried_egg`, its local parameter initially refers to the same integer. The assignment `available_eggs = use_eggs(available_eggs, 1)` reassigns only that local parameter to the returned count. It does not reassign the global variable, which still refers to `1`.

To update your actual kitchen inventory, overwrite the global `available_eggs` variable with the new number of eggs returned by your `make_fried_egg` function.

At the very bottom of your code, call the `make_fried_egg` function, passing `available_eggs` as the argument, and assign the result back to the global `available_eggs` variable.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-kitchen-inventory-tracker/6a3ea8a55317ba7a08e21d5b.md).
