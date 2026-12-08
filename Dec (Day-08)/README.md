# Day 8 — Doubly Linked List Basics

## Overview

Implemented a doubly linked list from scratch using nodes containing both `prev` and `next` references. Practised designing the structure and inserting nodes at both ends.

## Problems Completed

| No. | Problem | Main Concept |
|---|---|---|
| 1 | Design Doubly Linked List | DLL operations |
| 2 | Insert at Head of DLL | Head pointer update |
| 3 | Insert at Tail of DLL | Tail insertion |

## Approaches and Complexities

1. Design Doubly Linked List: Implemented retrieval, insertion, and deletion using forward and backward links. Time: O(n) for indexed operations; O(1) for head and tail insertion.
2. Insert at Head: Connected the new node before the current head. Time: O(1).
3. Insert at Tail: Traversed to the last node and connected the new node. Time: O(n).

## Concepts Practised

- Node with `prev` and `next`.
- Forward and backward traversal.
- Head and tail management.
- Insertion at both ends.
- Maintaining correct bidirectional connections.

## Technology

Python — no library imports.

## Learning Outcome

Understood how doubly linked lists maintain connections in both directions and how insertion operations update neighbouring nodes.
