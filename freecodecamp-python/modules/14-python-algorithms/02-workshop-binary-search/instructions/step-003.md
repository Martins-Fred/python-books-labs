# Step 3

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-binary-search/step-3) · [Completed code](../steps/step-003.py)

# Lesson

In binary search, there is the lowest possible index and the highest possible index.

The lowest possible index represents the leftmost boundary in the current portion of the values being searched within, in this case, `search_list`. The highest possible index, on the other hand, represents the rightmost boundary in the values being searched.

To account for those two, you have to consider the entire list being searched. So, inside the `binary_search` function, define a `low` variable with a value of `0`, and a `high` variable with a value that accounts for the last index in the list being searched.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-binary-search/683ec95f2f8781355556ff7b.md).
