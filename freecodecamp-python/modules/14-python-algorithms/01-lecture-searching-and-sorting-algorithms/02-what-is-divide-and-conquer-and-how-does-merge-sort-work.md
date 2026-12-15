# What Is Divide and Conquer, and How Does Merge Sort Work?

[Website](https://www.freecodecamp.org/learn/python-v9/lecture-searching-and-sorting-algorithms/what-is-divide-and-conquer-and-how-does-merge-sort-work) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/lecture-searching-and-sorting-algorithms/68910fc037a90c285107af04.md)

# Lesson

The divide and conquer paradigm in computer science is a technique for recursively breaking down problems into smaller sub-problems. One of the key aspects of this technique is recursion, which happens when a function calls itself repeatedly until a base case is reached. In this lesson, we will take a look at the merge sort algorithm to better understand how the divide and conquer technique works.

Let's say we had this list of numbers:

```md
42 37 53 17
```

The goal is to sort that list from smallest to largest using the merge sort algorithm. The first step is to divide that list in half:

```md
42 37 | 53 17
```

Then we need to look at the left side of the list:

```md
42 37
```

We take that sublist and divide it in half again until each sublist has only one item in it:

```md
42 | 37
```

A list with only one item in it is sorted by default. Next we need to merge each of those one-element sublists into a sorted list:

```md
37 42
```

Then we follow the same process for the right side of the original list:

```md
# right side of original list
53 17

# divide the list in half
53 | 17

# merge the lists in sorted order
17 53
```

Now that both halves of the original list are sorted, we merge those two halves together and sort the elements:

```markdown
17 37 42 53
```

Here is what the algorithm looks like in code:

```py
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    sorted_list = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])

    return sorted_list
```

The time complexity for merge sort would be `O(n log n)` because the list is continuously divided in half (`log n`) and then merged together (`O(n)`). Unlike other sorting algorithms like bubble sort, merge sort is not sorted in place and has a space complexity of `O(n)`.

# Knowledge checks

## Prompt

What is the divide and conquer paradigm in computer science?

## Choices

A technique for detecting a cycle in function value iterations using just two iterators.

### Explanation

Review the beginning of the lesson.

---

An algorithm for comparing two elements and swapping them from smallest to largest if needed.

### Explanation

Review the beginning of the lesson.

---

A technique for recursively breaking down problems into smaller sub-problems.

---

An algorithm to compute the shortest connecting network for points in a plane.

### Explanation

Review the beginning of the lesson.

## Video Solution

3

## Prompt

What is the time complexity for the merge sort algorithm?

## Choices

`O(n log n)`

---

`O(log n²)`

### Explanation

Review the end of the lesson.

---

`O(n³ log n)`

### Explanation

Review the end of the lesson.

---

`O(log n³)`

### Explanation

Review the end of the lesson.

## Video Solution

1

## Prompt

What is the space complexity for the merge sort algorithm?

## Choices

`O(n²)`

### Explanation

Review the end of the lesson.

---

`O(1)`

### Explanation

Review the end of the lesson.

---

`O(n log n)`

### Explanation

Review the end of the lesson.

---

`O(n)`

## Video Solution

4
