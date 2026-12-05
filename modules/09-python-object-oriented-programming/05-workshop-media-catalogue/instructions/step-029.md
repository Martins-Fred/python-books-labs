# Step 29

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-media-catalogue/step-29) · [Completed code](../steps/step-029.py)

# Lesson

It would be nice to validate the item passed to the `add` method before adding it to the catalogue.

Create an `if` statement that uses `isinstance` to check if `media_item` is not an instance of `Movie` and raise a `TypeError` with the message `Only Movie or TVSeries instances can be added`.

Note that `isinstance(obj, ClassName)` returns `True` if `obj` is an instance of `ClassName` or *any of its subclasses*, because it considers the full inheritance chain.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-media-catalogue/68b94e26d2216958479e24bf.md).
