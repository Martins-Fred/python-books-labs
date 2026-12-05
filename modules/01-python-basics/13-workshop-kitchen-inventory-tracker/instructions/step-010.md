# Step 10

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-kitchen-inventory-tracker/step-10) · [Completed code](../steps/step-010.py)

# Lesson

Now that your `use_eggs` function is complete, you can test it out. When calling a function that requires **parameters**, you pass the specific values inside the parentheses. These values are known as **arguments**.

Here is an example of how to call a function with arguments:

```py
def calculate_sum(a, b):
    print(a + b)
calculate_sum(3, 1) # Output: 4
```

In this example, the first two lines are the function definition, where `a` and `b` are the parameters. The last line, `calculate_sum(3, 1)`, is the function call. The values `3` and `1` are the arguments. They are matched to the parameters by position, so `3` is assigned to `a` and `1` is assigned to `b`.

At the bottom of your code, call your `use_eggs` function and pass it two arguments: the global `available_eggs` variable and the number `1` (representing the number of eggs you want to use).

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-kitchen-inventory-tracker/6a3e6fd08125dfa615cb431b.md).
