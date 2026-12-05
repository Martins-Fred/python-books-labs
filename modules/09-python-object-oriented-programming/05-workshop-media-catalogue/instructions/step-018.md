# Step 18

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-media-catalogue/step-18) · [Completed code](../steps/step-018.py)

# Lesson

The `super` function is used to refer to the parent class without naming it explicitly. For example, `super().__init__(arg1, arg2, ...)` calls the `__init__` method defined in the parent class.

At the moment, you have effectively overridden the `__init__` method inherited from `Movie`. This means that a `TVSeries` object will have only a `seasons` attribute and a `total_episodes` attribute. This is not what you want.

To keep all the code defined in the `Movie` class' `__init__`, use `super` to call the parent's `__init__`. Note that you'll need to pass in the arguments required by the method. In this case, `title`, `year`, `director`, and `duration`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-media-catalogue/68b804f3be853a355f055fef.md).
