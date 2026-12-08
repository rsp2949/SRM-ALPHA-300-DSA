# Day 7 — Linked List Reversal and Rearrangement

## Overview

Practised palindrome checking, odd-even node rearrangement, and pairwise node swapping using pointer manipulation without converting linked lists into arrays.

## Problems Completed

| No. | Problem | Main Concept |
|---|---|---|
| 1 | Palindrome Linked List | Reverse second half |
| 2 | Odd Even Linked List | Position-based rearrangement |
| 3 | Swap Nodes in Pairs | Pointer re-wiring |

## Approaches and Complexities

1. Palindrome Linked List: Reverse the second half, compare both halves, and restore the original list. Time: O(n), Space: O(1).
2. Odd Even Linked List: Separate odd-position and even-position nodes, then connect both groups. Time: O(n), Space: O(1).
3. Swap Nodes in Pairs: Reconnect adjacent nodes using a dummy node. Time: O(n), Space: O(1).

## Concepts Practised

- Slow and fast pointers.
- Reversing half a linked list.
- Odd-even position grouping.
- Pairwise node swapping.
- Dummy node technique.

## Technology

Python — no library imports.

## Learning Outcome

Learned to rearrange linked-list nodes efficiently by changing pointers instead of using additional arrays.
