# Step 14

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-pin-extractor/step-14) · [Completed code](../steps/step-014.py)

# Lesson

The function extracts the code from the poem, but there is an edge case to consider: a line could be shorter than expected, which would cause an error. You can try this by removing the word `bright` from the poem.

Put the line `secret_code += str(len(words[line_index]))` in an `if` statement that checks that there are enough words in the `words` list.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-pin-extractor/6855918e87c33c6979d21d3f.md).
