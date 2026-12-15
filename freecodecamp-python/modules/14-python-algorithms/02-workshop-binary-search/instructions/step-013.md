# Step 13

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-binary-search/step-13) · [Completed code](../steps/step-013.py)

# Lesson

Finally, if the `value` is not found at the middle and is also not greater than `value_at_middle`, then the `value` must be less than `value_at_middle`, so if it's in the list, it must be on the left. The `else` block will handle this.

So, finish up the loop by removing the `break` keyword and adding an `else` block. Inside it, update the `high` variable by subtracting `1` from `mid`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-binary-search/684165a72e33e26a40904f8b.md).
