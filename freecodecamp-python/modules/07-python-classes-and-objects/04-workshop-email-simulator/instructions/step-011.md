# Step 11

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-email-simulator/step-11) · [Completed code](../steps/step-011.py)

# Lesson

The `User` class needs a method to send emails to other users. When sending an email, you'll create a new `Email` object and add it to the receiver's inbox.

Create a method called `send_email` in your `User` class. This method should take parameters for `receiver`, `subject`, and `body`. 

Inside the method, create a new `Email` object with the following parameter values and assign it to a variable named `email`:

- `sender`: `self` (the current user)
- `receiver`: `receiver` (the user receiving the email)
- `subject`: `subject` (the subject of the email)
- `body`: `body` (the body of the email)

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-email-simulator/6859400f8f7f872e50e1238c.md).
