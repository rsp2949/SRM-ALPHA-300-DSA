# Day 15 — Building Circular Linked Lists

## Overview

Focused on creating and maintaining circular linked lists using direct pointer manipulation.

## Problems Solved

1. Design Circular Linked List
2. Count Nodes in Circular LL
3. Insert into a Sorted Circular Linked List

## Implementation

| Problem | Technique | Time Complexity |
|---|---|---|
| Design Circular LL | Head and tail pointer operations | O(1) for head/tail operations |
| Count Nodes | Circular traversal | O(n) |
| Sorted Insertion | Ordered pointer traversal | O(n) |

## Edge Cases Considered

- Empty circular list
- Single-node circular list
- Insertion at the beginning
- Insertion at the end
- Insertion between existing nodes
- Maintaining `tail.next = head`

## Key Learnings

- Building real circular pointers.
- Recognising the end of circular traversal.
- Maintaining circular connections after insertion.
- Handling sorted circular linked lists.
