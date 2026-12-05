# Step 9

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-movie-ticket-booking-calculator/step-9) · [Completed code](../steps/step-009.py)

# Lesson

You should also handle the case when the user does not qualify for a membership discount.

Add an `else` clause to your `if` statement and print `User does not qualify for membership discount` inside the `else` body.

You also want to display the updated value of `discount`. Since it's an amount of money, it should be shown with two decimal places.

As you learned in a previous lesson, you can do this with the `.2f` format specification inside an f-string. It works with integers too, so a value like `3` is displayed as `3.00`.

Below the `if...else` statement, use an f-string to print `Discount:` followed by a space and `discount` formatted to two decimal places. Then, check the output in the terminal.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-movie-ticket-booking-calculator/6958e0ecc121b0ae3dd9c5e0.md).
