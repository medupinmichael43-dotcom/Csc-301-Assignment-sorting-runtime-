"""
Assignment: Checking the Running Time of Sorting Algorithms
Student Name: Medupin Michael 
Matric Number: 230502034
Department: Computer Science
course code: CSC301

Description:
This program uses the list [5, 8, 16, 10, 3, 1, 4]
to check the running time of different sorting algorithms.
"""

import time


# Bubble Sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


# Selection Sort
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]


# Insertion Sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


# Main program
if __name__ == "__main__":

    numbers = [5, 8, 16, 10, 3, 1, 4]

    # Bubble Sort
    data = numbers.copy()
    start = time.time()
    bubble_sort(data)
    end = time.time()
    print("Bubble Sort Result:", data)
    print("Bubble Sort Running Time:", end - start, "seconds\n")

    # Selection Sort
    data = numbers.copy()
    start = time.time()
    selection_sort(data)
    end = time.time()
    print("Selection Sort Result:", data)
    print("Selection Sort Running Time:", end - start, "seconds\n")

    # Insertion Sort
    data = numbers.copy()
    start = time.time()
    insertion_sort(data)
    end = time.time()
    print("Insertion Sort Result:", data)
    print("Insertion Sort Running Time:", end - start, "seconds")