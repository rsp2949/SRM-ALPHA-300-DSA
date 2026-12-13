# Day 13 — Advanced DLL Techniques

## Overview

Focused on advanced linked list manipulation using circular connections, dictionary-based cloning, and group-wise reversal.

## Problems Solved

1. Rotate a Doubly Linked List
2. Clone Doubly Linked List with Random Pointer
3. Reverse DLL in Groups of K

## Implementation

| Problem | Technique | Time Complexity |
|---|---|---|
| Rotate DLL | Circular connection and repositioning | O(n) |
| Clone DLL | Dictionary-based node mapping | O(n) |
| Reverse in Groups | Pointer reversal and reconnection | O(n) |

## Edge Cases Considered

- Empty and single-node lists
- Rotation by multiples of list length
- Random pointers referencing the same node
- Random pointers containing None
- Group size larger than the list
- Incomplete final group

## Key Learnings

- Manipulating circular DLL connections.
- Cloning nodes while preserving relationships.
- Reversing groups without auxiliary arrays or stacks.
- Maintaining both `prev` and `next` connections.
