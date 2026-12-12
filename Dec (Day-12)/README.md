# Day 12 — Hash Map + Doubly Linked List

## Overview

Focused on combining a dictionary and doubly linked list to build an efficient cache. Practised moving and deleting nodes in constant time.

## Problems Solved

1. Design LRU Cache
2. Move a Node to Front of DLL
3. Delete Last Node of DLL

## Implementation

| Problem | Technique | Time Complexity |
|---|---|---|
| Design LRU Cache | Dictionary + DLL | O(1) |
| Move Node to Front | Direct pointer re-wiring | O(1) |
| Delete Last Node | Tail pointer manipulation | O(1) |

## Edge Cases Considered

- Cache capacity equal to zero
- Accessing a key that does not exist
- Updating an existing cache key
- Moving the current head node
- Deleting from an empty or single-node DLL

## Key Learnings

- Combining hash maps with linked lists.
- Maintaining LRU and MRU ordering.
- Performing node operations without traversal.
- Achieving O(1) cache operations without library shortcuts.
