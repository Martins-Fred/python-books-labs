# Step 18

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-movie-ticket-booking-calculator/step-18) · [Completed code](../steps/step-018.py)

# Lesson

In Python, an `if` statement can also be placed inside the body of another `if` statement. This is called a nested `if` statement.

A nested `if` statement allows you to check an additional condition only after the first condition has already been satisfied. The inner `if` statement will run only if the outer `if` condition is true.

```py
if condition1:
    # Code to execute if condition1 is True
    if condition2:
        # Code to execute if both conditions are True
```

Now you will calculate service charges based on the type of seat the user has selected.

Inside the body of the last `if` statement, below the `print('Ticket booking condition satisfied')` line, create a variable named `service_charges` and set it to `0`. Make sure to indent your code by four spaces to keep it inside the outer `if` statement body.

Then, create a nested `if` statement to check if `seat_type` is equal to `Premium`. Inside the body of the nested `if` statement, update the `service_charges` value to `5`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-movie-ticket-booking-calculator/6958e59845777391b86d7331.md).
