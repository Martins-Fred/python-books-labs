# Step 15

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-merge-sort/step-15) · [Completed code](../steps/step-015.py)

# Lesson

The `while` loop you created compares one element from `left_part` with another in `right_part`, then adds the smaller element to the main `array` list.

It will continue this operation until there are no elements left to be compared. But `left_part` may still have elements left while `right_part` has none, and vice versa.

Create another `while` loop that runs when `left_array_index` is less than `len(left_part)`. In the next steps, you'll use it to copy the remaining elements in `left_part` into the `array` list.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-merge-sort/656710d1e0ec62253426db24.md).
