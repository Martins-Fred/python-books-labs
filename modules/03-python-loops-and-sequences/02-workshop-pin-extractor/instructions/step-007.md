# Step 7

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-pin-extractor/step-7) · [Completed code](../steps/step-007.py)

# Lesson

As you learned in a previous lesson, the `enumerate` function allows you to keep track of the index while looping over an iterable:

```py
fruits = ['apple', 'plum', 'bananas']

for index, item in enumerate(fruits):
    print(index, item)

# 0 apple
# 1 plum
# 2 bananas
```

The nth digit of the secret code comes from the nth word of the nth line, so you need to know each line's index.

Change the loop so that it iterates on `enumerate(lines)`, and add another loop variable before `line` named `line_index`.

Also, update the `print` call to `print(line_index, line)`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-pin-extractor/685578aae65e4106ad2b4300.md).
