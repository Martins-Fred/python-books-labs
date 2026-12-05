# Step 3

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-movie-ticket-booking-calculator/step-3) · [Completed code](../steps/step-003.py)

# Lesson

As you learned in previous lessons, in Python, an `if` statement can be used to run code depending on if a condition is true.

An `if` statement consists of the `if` keyword, followed by a condition and a colon. The code to run when the condition is true, which must be indented, is called the body of the `if` statement.

```py
if condition:
    # Code to execute if condition is True
```

A condition is often a comparison between two values. The greater than operator, `>`, evaluates to `True` when the left value is greater than the right value, and `False` otherwise:

```py
score = 85
print(score > 70) # True
print(score > 90) # False
```

Because a comparison returns a `True` or `False` value, you can use it directly as the condition of an `if` statement:

```py
if score > 70:
    print('You passed')
```

In this step, you will check if the user is eligible to book a movie ticket based on their age.

Create an `if` statement to check if `age` is greater than `17`. Inside the body of the `if` statement, print `User is eligible to book a ticket`. This will print the message only when the user's age is greater than `17`.

Remember to indent the body of the `if` statement and surround the message with single or double quotes inside the `print()` call.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-movie-ticket-booking-calculator/6958dd85587e10c99162dd81.md).
