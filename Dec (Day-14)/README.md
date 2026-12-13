# Day 14 — Sorting Doubly Linked Lists

## Overview

Practised sorting doubly linked lists using insertion sort and merge sort. Also implemented flattening of a multilevel doubly linked list through recursive pointer manipulation.

## Problems Completed

1. Sort a DLL using Insertion Sort
2. Sort a DLL using Merge Sort
3. Flatten a Multilevel Doubly Linked List

## Approaches

- **Insertion Sort:** Maintained a sorted portion and inserted each remaining node into its correct position.
- **Merge Sort:** Divided the DLL using slow and fast pointers, recursively sorted both halves, and merged them.
- **Flatten DLL:** Recursively flattened child lists and connected them to the main list.

## Concepts Practised

- Insertion sort on linked structures
- Merge sort and divide-and-conquer
- Slow and fast pointers
- Recursive pointer manipulation
- Multilevel DLL traversal
- Maintaining `prev` and `next` connections

## Learning Outcome

Understood how sorting algorithms can be implemented directly on linked structures without converting them into arrays or using built-in sorting functions.
