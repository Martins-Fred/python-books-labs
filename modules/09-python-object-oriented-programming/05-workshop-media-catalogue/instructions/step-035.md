# Step 35

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-media-catalogue/step-35) · [Completed code](../steps/step-035.py)

# Lesson

Since you are storing the object causing the exception in the exception object, you can make some use of it.

After your existing `print` call, add `print(f'Unable to add {e.obj}: {type(e.obj)}')`.

These kinds of messages can be extremely useful when you are trying to debug your code.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-media-catalogue/68b970cf5f000fafa537dbbd.md).
