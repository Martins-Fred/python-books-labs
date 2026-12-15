# Step 4

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-bill-splitter/step-4) · [Completed code](../steps/step-004.py)

# Lesson

Now that you have stored the individual costs, you can calculate the total. 

Recall that the `+=` operator adds a value to an existing variable and updates it at the same time. For example:

```py
total = 10
total += 2 + 2 + 1
print(total)  # total is now 15
```

Use the `+=` operator once to add `appetizers`, `main_courses`, `desserts`, and `drinks` to `running_total`.

Finally, use `print()` to display the string `Total bill so far:` followed by a space and the value of `running_total`.

**Note:** You might notice that the output has more decimal digits than expected. As you learned in a previous lesson, this happens because numbers are stored in binary, and many decimal values cannot be represented exactly in this format, which leads to rounding errors. You'll clean up how this value is displayed in the next step.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-bill-splitter/6982684f3a25f379e195a5fc.md).
