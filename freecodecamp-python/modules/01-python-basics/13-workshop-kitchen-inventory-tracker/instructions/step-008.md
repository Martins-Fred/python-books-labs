# Step 8

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-kitchen-inventory-tracker/step-8) · [Completed code](../steps/step-008.py)

# Lesson

If you don't have enough eggs, you shouldn't try to cook! You need a way to stop the function from running any further.

You can use the `return` keyword for this. When a function hits a `return` statement, it stops executing immediately and passes the returned value back to where it was called.

For example:

```py
def cook_dish():
    message = "The dish is ready to serve!"
    return message
    print("This line will never run.")

print(cook_dish())  # Output: The dish is ready to serve!
```

Inside your `if` block, below the print statement, use the `return` keyword to return the value of `available_eggs`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-kitchen-inventory-tracker/6a3e6ad6b9554e31dcc30cd6.md).
