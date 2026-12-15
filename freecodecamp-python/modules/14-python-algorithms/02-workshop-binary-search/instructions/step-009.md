# Step 9

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-binary-search/step-9) · [Completed code](../steps/step-009.py)

# Lesson

You need to test out things so you will understand the flow of the algorithm at this initial stage.

The loop does not yet update `low` or `high`. If the middle value does not match the target, it will keep checking the same value indefinitely. To avoid it, you need to stop the loop after one check.

Just after the `if` statement, use the `break` keyword to break out of the `while` loop. Then, after the `while` loop, return an empty list to signify that the value was not found.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-binary-search/683ec95f2f8781355556ff81.md).
