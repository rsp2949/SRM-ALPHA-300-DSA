# Day 10 — DLL Insertion and Deletion

## Overview

Practised insertion and deletion operations in doubly linked lists using direct pointer manipulation without converting the list into an array.

## Problems Completed

1. Insert at Position in DLL
2. Delete at Position in DLL
3. Delete Node Given Only Its Pointer

## Approaches

- **Insert at Position:** Traversed to the target position and connected the new node using `prev` and `next`.
- **Delete at Position:** Located the target node and reconnected its previous and next nodes.
- **Delete Given Pointer:** Removed a node by directly connecting its neighbouring nodes.

## Concepts Practised

- Doubly linked list insertion
- Doubly linked list deletion
- Bidirectional pointer updates
- Position-based traversal
- Constant-time pointer manipulation

## Learning Outcome

Improved understanding of DLL pointer re-wiring and handling head, middle, and boundary positions without using array conversion.
