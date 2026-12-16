# Day 16 — Circular Linked List Techniques

## Overview

Focused on modifying circular linked lists and identifying their structure using pointer-based algorithms.

## Problems Solved

1. Delete Node in Circular Linked List
2. Split a Circular Linked List into Two Halves
3. Check if a Linked List is Circular

## Implementation

| Problem | Technique | Time Complexity |
|---|---|---|
| Delete Node | Pointer traversal and reconnection | O(n) |
| Split into Two Halves | Slow and fast pointers | O(n) |
| Check Circularity | Floyd's cycle detection | O(n) |

## Edge Cases Considered

- Empty circular list
- Single-node circular list
- Deleting the head node
- Deleting a missing value
- Odd and even list lengths
- A cycle that does not begin at the head

## Key Learnings

- Maintaining circular connections after deletion.
- Splitting a circular list without breaking its structure.
- Detecting cycles using constant auxiliary space.
- Distinguishing a circular list from a list containing a cycle elsewhere.
