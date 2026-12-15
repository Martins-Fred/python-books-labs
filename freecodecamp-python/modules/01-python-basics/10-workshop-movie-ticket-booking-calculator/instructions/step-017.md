# Step 17

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-movie-ticket-booking-calculator/step-17) · [Completed code](../steps/step-017.py)

# Lesson

There is one more exception to the booking rules. Users who are at least `18` years old but younger than `21` can book evening shows if they are members.

As you saw in the previous step, `and` has a higher precedence than `or`, so conditions joined with `and` are grouped together, as if they were wrapped in parentheses. You can use parentheses `()` to change how conditions are grouped.

```py
if condition1 and (condition2 or condition3):
    # Code to execute if conditions evaluate to True
else:
    # Code to execute if conditions evaluate to False
```

Update the condition of the `if age >= 21 or age >= 18 and show_time != 'Evening':` line to add another condition using the `or` operator to check if `is_member` is truthy. Use parentheses `()` to group the `show_time != 'Evening'` and `is_member` conditions together as shown in the above example.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-movie-ticket-booking-calculator/6960ba6e6c95ed4ad896c6f2.md).
