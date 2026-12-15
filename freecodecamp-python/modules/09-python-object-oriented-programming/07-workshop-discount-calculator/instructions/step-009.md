# Step 9

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-discount-calculator/step-9) · [Completed code](../steps/step-009.py)

# Lesson

As discussed in the previous lesson, abstract methods are methods that must be implemented by any concrete class that inherits from the abstract base class. They serve as a contract, ensuring that all discount strategies will have certain required methods.

Inside your `DiscountStrategy` class, define a method named `is_applicable`. Use the `@abstractmethod` decorator above the method definition. The method should have the following parameters: `self`, `product`, and `user_tier`. Use the `pass` statement in the method body.

Add type hints to make the method signature clear: `product` should be of type `Product`, `user_tier` should be of type `str`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-discount-calculator/68e5293bd00d2fe134f58982.md).
