# Step 9

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-bill-splitter/step-9) · [Completed code](../steps/step-009.py)

# Lesson

The `:.2f` format specifier you've been using only changes how numbers are displayed. The values themselves still have all their decimal places. To get a number that is actually rounded and can be used in further calculations, you can use the `round()` function.

In an earlier lesson, you learned that the `round()` function takes two arguments: the number you want to round and the number of decimal places to keep. Here's an example:

```py
num = 4.815162342
round(num, 3) # 4.815
```

Use the `round()` function to round `final_bill` to two decimal places and assign the result to a new variable named `each_pays`.

Then, use `print()` to display the string `Each person pays:` followed by a space and your `each_pays` variable. Don't format the number this time.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-bill-splitter/697a7f71ebfcd9e4cacd69c2.md).
