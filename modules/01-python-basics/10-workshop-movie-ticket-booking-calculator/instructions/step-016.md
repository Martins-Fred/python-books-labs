# Step 16

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-movie-ticket-booking-calculator/step-16) · [Completed code](../steps/step-016.py)

# Lesson

Users who are at least `18` years old but younger than `21` can book tickets, but only when the `show_time` is not `Evening`.

The inequality operator (`!=`) checks whether two values are not equal. It evaluates to `True` when the values are different, and `False` when they are the same:

```py
day = 'Monday'
print(day != 'Sunday') # True
print(day != 'Monday') # False
```

When `and` and `or` are used in the same expression, `and` has a higher precedence than `or`. This means the conditions joined with `and` are grouped together, as if they were inside parentheses. Precedence determines grouping, while short-circuiting determines whether the right operand needs to be evaluated:

```py
has_key = True
knows_code = False
is_daytime = False

print(has_key or knows_code and is_daytime) # True
```

In the example above, the expression is grouped as `has_key or (knows_code and is_daytime)`. Since `has_key` is `True`, `or` short-circuits: Python skips `knows_code and is_daytime`, and the result is `True`.

Update the condition of the `if age >= 21:` line. Use the `and` operator to build an expression checking if `age` is greater than or equal to `18` and `show_time` is not `Evening`. Then use the `or` operator to combine that expression with the existing condition. Do not create new variables.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-movie-ticket-booking-calculator/6960b8632b9544d1f57295f4.md).
