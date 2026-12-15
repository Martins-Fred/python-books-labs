# Step 12

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-kitchen-inventory-tracker/step-12) · [Completed code](../steps/step-012.py)

# Lesson

A function can call another function and use its returned value. For example:

```py
def calculate_sum(a, b):
    return a + b

def show_total(a, b):
    total = calculate_sum(a, b)
    print(total)

show_total(3, 4) # 7
```

Here, `show_total` calls `calculate_sum`, assigns its returned value to the local variable `total`, and prints it.

Next, you will create a function that checks whether an egg is available and calls `use_eggs` to use it. Below your `print(available_eggs)` statement, define an empty function called `make_fried_egg` that takes `available_eggs` as its only parameter.

Use the `pass` keyword inside the body for now.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-kitchen-inventory-tracker/6a3e71a0a3a44260e675b157.md).
