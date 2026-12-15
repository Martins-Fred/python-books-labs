# Step 11

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-binary-search/step-11) · [Completed code](../steps/step-011.py)

# Lesson

You can see that the first call returns `[3]`. That's because `3` is the middle value in `[1, 2, 3, 4, 5]`.

On the other hand, the second call returns an empty list. This happens because, after checking the middle value, the loop currently lacks the logic to narrow the search range by updating the `low` or `high` variables. It only acts as a single midpoint check and then finishes without further searching.

To allow the binary search to continue narrowing its search, add an `elif` block that checks if `value` is greater than `value_at_middle`. Add the `pass` keyword inside the `elif` for now.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-binary-search/683ec95f2f8781355556ff83.md).
