# Day 11 — Two-Pointer Problems in DLL

## Overview

Focused on solving palindrome, pair-sum, and triplet-sum problems using bidirectional traversal in doubly linked lists.

## Problems Solved

1. Palindrome Doubly Linked List
2. Find Pairs with Given Sum in Sorted DLL
3. Find Triplet with Given Sum in Sorted DLL

## Implementation

| Problem | Technique | Time Complexity |
|---|---|---|
| Palindrome DLL | Compare head and tail | O(n) |
| Pair Sum | Two pointers | O(n) |
| Triplet Sum | Fixed node + two pointers | O(n²) |

## Edge Cases Considered

- Empty and single-node lists
- Odd and even list lengths
- No matching pair or triplet
- Fewer than three nodes
- Pointers meeting or crossing

## Key Learnings

- Applying two-pointer logic without array conversion.
- Traversing a DLL from both directions.
- Using sorted order to reduce unnecessary comparisons.
- Extending pair-sum logic to triplet-sum problems.
