# Dictionaries and Sets Quiz

[Website](https://www.freecodecamp.org/learn/python-v9/quiz-dictionaries-and-sets/quiz-dictionaries-and-sets) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/quiz-dictionaries-and-sets/67f412ac59601c4151b763da.md)

# Lesson

To pass the quiz, you must correctly answer at least 18 of the 20 questions below.

# Quiz practice

## Question set

### Question

#### Prompt

What is a dictionary?

#### Other choices

A data structure that only holds strings and lists.

---

A data structure that is a collection of key-value pairs that only accept large numbers.

---

A data structure that only holds a collection of tuples.

#### Answer

A data structure that is a collection of key-value pairs.

### Question

#### Prompt

Which of the following is the correct syntax for a dictionary?

#### Other choices

```py
dictionary = {
    <key1: value1>,
    <key2: value2>
}
```

---

```py
dictionary = {
    (key1: value1),
    (key2: value2)
}
```

---

```py
dictionary = {
    [key1: value1],
    [key2: value2]
}
```

#### Answer

```py
dictionary = {
    key1: value1,
    key2: value2
}
```

### Question

#### Prompt

Which of the following is true about dictionaries?

#### Other choices

Keys must be at least two characters in length.

---

Keys must include a special symbol.

---

Keys must include at least one number.

#### Answer

Keys must be unique.

### Question

#### Prompt

Which of the following constructors can be used to create a dictionary?

#### Other choices

`diction()`

---

`dic()`

---

`dictionary()`

#### Answer

`dict()`

### Question

#### Prompt

Which of the following is the correct way to access a value from a dictionary?

#### Other choices

`dictionary<key>`

---

`dictionary/key/`

---

`dictionary{key}`

#### Answer

`dictionary[key]`

### Question

#### Prompt

Which of the following is the correct way to update a value in a dictionary?

#### Other choices

`pizza['name'] >> 'Margherita'`

---

`pizza['name'] << 'Margherita'`

---

`pizza['name'] == 'Margherita'`

#### Answer

`pizza['name'] = 'Margherita'`

### Question

#### Prompt

Which of the following methods can be used to retrieve a value associated with a key?

#### Other choices

`access()`

---

`set()`

---

`retrieve()`

#### Answer

`get()`

### Question

#### Prompt

What is a view object?

#### Other choices

A special object used to turn strings into dictionaries.

---

A way to view the content of a dictionary only if the dictionary has two or more key-value pairs.

---

A special object used to turn lists into dictionaries.

#### Answer

A way to see the content of a dictionary without creating a separate copy of the data.

### Question

#### Prompt

Which of the following methods returns a view object with all the key-value pairs in the dictionary?

#### Other choices

`lists()`

---

`dictionaries()`

---

`collections()`

#### Answer

`items()`

### Question

#### Prompt

Which of the following methods removes all of the key-value pairs from the dictionary?

#### Other choices

`empty()`

---

`replace()`

---

`remove()`

#### Answer

`clear()`

### Question

#### Prompt

What will be the output for the following code?

```py
products = {
    'Laptop': 990,
    'Smartphone': 600,
    'Tablet': 250,
    'Headphones': 70,
}

for product in products.items():
    print(product)
```

#### Other choices

```py
<'Laptop', 990>
<'Smartphone', 600>
<'Tablet', 250>
<'Headphones', 70>
```

---

```py
'Laptop', 990
'Smartphone', 600
'Tablet', 250
'Headphones', 70
```

---

```py
['Laptop', 990]
['Smartphone', 600]
['Tablet', 250]
['Headphones', 70]
```

#### Answer

```py
('Laptop', 990)
('Smartphone', 600)
('Tablet', 250)
('Headphones', 70)
```

### Question

#### Prompt

Which of the following is true about sets?

#### Other choices

Sets are mutable and ordered in reverse.

---

Sets are mutable and ordered.

---

Sets are immutable and unordered.

#### Answer

Sets are mutable and unordered.

### Question

#### Prompt

Which of the following is the correct way to create a set?

#### Other choices

`my_set = (1, 2, 3, 4, 5)`

---

`my_set = <1, 2, 3, 4, 5>`

---

`my_set = [1, 2, 3, 4, 5]`

#### Answer

`my_set = {1, 2, 3, 4, 5}`

### Question

#### Prompt

Which of the following functions is used to create an empty set?

#### Other choices

`create_set()`

---

`empty_set()`

---

`sets()`

#### Answer

`set()`

### Question

#### Prompt

What will be output to the terminal?

```py
my_set = {1, 2, 3, 4, 5, 6}
my_set.add(5)

print(my_set)
```

#### Other choices

`SyntaxError`

---

`RangeError`

---

`{1, 2, 3, 4, 5, 5, 6}`

#### Answer

`{1, 2, 3, 4, 5, 6}`

### Question

#### Prompt

Which of the following methods checks if a set is a subset? 

#### Other choices

`issub()`

---

`isset()`

---

`subset()`

#### Answer

`issubset()`

### Question

#### Prompt

Which of the following methods checks if two sets are disjoint?

#### Other choices

`joint()`

---

`isjoint()`

---

`disjoint()`

#### Answer

`isdisjoint()`

### Question

#### Prompt

What does the symmetric difference operator (`^`) do?

#### Other choices

It returns a new set with only the elements that the sets have in common.

---

It finds the difference between the sets and updates the first set with that result.

---

It returns a new set with the elements of the first set that are not in the other set. 

#### Answer

It returns a new set with the elements that are either in the first or the second set, but not both.

### Question

#### Prompt

Which of the following Python standard library modules is used for generating random numbers?

#### Other choices

`set_random`

---

`get_random`

---

`rand`

#### Answer

`random`

### Question

#### Prompt

Which of the following Python standard library modules is used for working with regular expressions?

#### Other choices

`regex`

---

`reg`

---

`r`

#### Answer

`re`
