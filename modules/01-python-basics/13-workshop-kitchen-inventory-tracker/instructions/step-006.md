# Step 6

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-kitchen-inventory-tracker/step-6) · [Completed code](../steps/step-006.py)

# Lesson

Now that you know what's in your kitchen, you can use those items to cook. To do this, create a new function that accepts parameters. Think of parameters as placeholders for the data you pass into the function when calling it.

Here is a function that accepts two parameters, `a` and `b`, and prints their sum to the terminal.

```py
def calculate_sum(a, b):
    print(a + b)

calculate_sum(3, 1) # Output: 4
```

Below your `check_kitchen_stock` function, define an empty function named `use_eggs` that accepts two parameters: `available_eggs` and `eggs_to_use`, in that order.

Note that if you give a parameter the exact same name as a global variable (like `available_eggs`), the function will use its own local parameter `available_eggs` instead of the global one. This is known as name shadowing since the local variable "shadows" the global one.

Use the `pass` keyword inside the body for now.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-kitchen-inventory-tracker/6a3e5ccb99fd6053af9032a1.md).
