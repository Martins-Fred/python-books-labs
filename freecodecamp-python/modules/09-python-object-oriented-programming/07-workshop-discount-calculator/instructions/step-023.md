# Step 23

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-discount-calculator/step-23) · [Completed code](../steps/step-023.py)

# Lesson

Now you need a way to manage multiple discount strategies and find the best price.

Create a class named `DiscountEngine`. This class will manage all discount strategies and calculate the best price for a product.

Give it an `__init__` method that takes `self` and `strategies` as parameters, where `strategies` has a type hint of `list[DiscountStrategy]`. Using `list[DiscountStrategy]` specifies that the parameter is a list containing `DiscountStrategy` objects. The return type of the method should be `None`. Inside the `__init__` method, store `strategies` as an instance attribute.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-discount-calculator/68e52994bc7ea2e3dec530a1.md).
