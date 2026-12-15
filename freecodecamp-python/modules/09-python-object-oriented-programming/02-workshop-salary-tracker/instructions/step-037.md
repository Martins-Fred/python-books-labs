# Step 37

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-salary-tracker/step-37) · [Completed code](../steps/step-037.py)

# Lesson

Now that the `salary` setter is created, update `__init__` to call it instead of assigning directly to `self._salary`. Change `self._salary = Employee._base_salaries[level]` to `self.salary = Employee._base_salaries[level]`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-salary-tracker/69c2293ea0ecd3718984451b.md).
