# Step 14

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-movie-ticket-booking-calculator/step-14) · [Completed code](../steps/step-014.py)

# Lesson

The `or` operator is used to check whether at least one of two conditions is true. Here's how you can use it with a comparison in an `if` statement:

```py
day = 'Sunday'
is_raining = False

if day == 'Sunday' or is_raining:
    print('Stay at home')
```

In the example above, `Stay at home` is printed because the first condition is true, even though `is_raining` is `False`.

Extra charges should also apply on weekends. Update the condition of the `if show_time == 'Evening':` line by using the `or` operator to combine the existing condition with a second condition checking if `is_weekend` is truthy.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-movie-ticket-booking-calculator/6960b308bf41cc39c9b4b438.md).
