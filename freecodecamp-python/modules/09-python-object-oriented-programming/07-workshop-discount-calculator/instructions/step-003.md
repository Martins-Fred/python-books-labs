# Step 3

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-discount-calculator/step-3) · [Completed code](../steps/step-003.py)

# Lesson

Right now, if you create an instance of `Product` and print it, you'll see a default object representation that isn't very informative. For example, it might look something like `<__main__.Product object at 0x7f9b8c2d1d30>`.

To convert the default object representation into a readable string, create a `__str__` method in your `Product` class that returns a string with the format `name - $price` (where `name` and `price` should be replaced with the values of the corresponding attributes).

Since `price` is an amount of money, use an f-string to display it to two decimal places. For example, a product named `Test Item` with a price of `25.5` should display as `Test Item - $25.50`. You'll test this in the coming steps.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-discount-calculator/68e529226b0defdff26c4a89.md).
