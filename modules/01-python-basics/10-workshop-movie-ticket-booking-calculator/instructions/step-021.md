# Step 21

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-movie-ticket-booking-calculator/step-21) · [Completed code](../steps/step-021.py)

# Lesson

In this final step, you will calculate the final price of the movie ticket using the values calculated in the previous steps.

The final ticket price is calculated by adding the extra charges and service charges to the base price, and then subtracting the discount.

To subtract one number from another, you can use the subtraction operator, `-`. You can also combine it with the `+` operator in the same expression:

```py
total_cost = 50
shipping = 5
coupon = 10

amount_due = total_cost + shipping - coupon
print(amount_due)  # 45
```

Inside the body of the last `if` statement, below the line that prints the service charges, calculate the final price of the ticket and store it in a variable named `final_price`.

Finally, use an f-string to print `Final price of ticket:` followed by a space and `final_price` formatted to two decimal places.

## Code source

Published solution. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-movie-ticket-booking-calculator/6958ea03cb1c4684c138754a.md).
