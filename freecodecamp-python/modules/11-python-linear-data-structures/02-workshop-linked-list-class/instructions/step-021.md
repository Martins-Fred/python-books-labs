# Step 21

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-linked-list-class/step-21) · [Completed code](../steps/step-021.py)

# Lesson

Next, create an `elif` statement that checks that `previous_node` is not `None`. Assign `current_node.next` to `previous_node.next` inside it.

With that, if the element to be removed is found and it's not in the head node, the `next` pointer of the previous node will be updated to skip over the current node (the element to be removed), removing it from the linked list.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-linked-list-class/688acb2053ac7978a06345f1.md).
