import sys
import time
import random

sys.setrecursionlimit(200000)

# 1.Bubble sort
def bubble_sort(arr):
    arr = arr[:] # copiez arrayul local pentru a nu-l modifica pe cel din main
    arr_len = len(arr)
    for i in range(arr_len):
        swapped = False
        for j in range(0, arr_len - i - 1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped: # optimizare pentru a incheia sortarea mai devreme in cazul in care nu mai are ce sorta algoritmul
            break
    return arr

# 2.Merge sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr[:]

    middle = len(arr) // 2 # impart arrayul in doua
    left = merge_sort(arr[:middle])
    right = merge_sort(arr[middle:])
    return merge(left, right)

def merge(left, right): # functie separata pentru interclasarea jumatatilor
    result_m = [] # rezultat merge sort separat pentru a nu interfera cu variabila result din main
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result_m.append(left[i])
            i += 1
        else:
            result_m.append(right[j])
            j += 1
    result_m.extend(left[i:])
    result_m.extend(right[j:])
    return result_m

# 3.Quick sort

# quick sort cu pivotul ultimul element
def quick_sort_last(arr):
    arr = arr[:] # din nou copiere pentru a nu interfera cu mainul
    quick_sort_last_helper(arr, 0, len(arr) - 1)
    return arr

def quick_sort_last_helper(arr, low, high):
    if low < high:
        p = partition_last(arr, low, high)
        quick_sort_last_helper(arr, low, p - 1)
        quick_sort_last_helper(arr, p + 1, high)

def partition_last(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
        arr[i+1], arr[high] = arr[high], arr[i+1]
    return i + 1


# quick sort cu random element
def quick_sort_random(arr):
    arr = arr[:]
    quick_sort_random_helper(arr, 0, len(arr) - 1)
    return arr

def quick_sort_random_helper(arr, low, high):
    if low < high:
        pivot_index = random.randint(low, high)
        arr[high], arr[pivot_index] = arr[pivot_index], arr[high]
        p = partition_random(arr, low, high)
        quick_sort_random_helper(arr, low, p - 1)
        quick_sort_random_helper(arr, p + 1, high)

def partition_random(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[j], arr[i] = arr[i], arr[j]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

# 4.Heap sort
def heap_sort(arr):
    arr = arr[:]
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1): # costruiesc maxheap-ul
        heapify(arr, n, i)

    for i in range(n - 1, 0, -1): # extrag elementele din heap progresiv
        arr[0], arr[i] = arr[i], arr[0] # mut radacina la sfarsit
        heapify(arr, i, 0) # refac proprietetea de heap
    return arr

def heapify(arr, n, i):
    maximum = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[maximum]:
        maximum = left
    if right < n and arr[right] > arr[maximum]:
        maximum = right

    if maximum != i:
        arr[i], arr[maximum] = arr[maximum], arr[i]
        heapify(arr, n, maximum)

# 5.Radix sort
# pentru baza 10
def radix_sort(arr):
    arr = arr[:]
    if len(arr) == 0:
        return arr

    maxim = max(arr)
    exp = 1
    while maxim // exp > 0:
        buckets = [[] for _ in range(10)] # 10 liste goale pentru fiecare cifra din b10 (0-9) aka bucket-uri
        for number in arr:
            digit = (number // exp) % 10
            buckets[digit].append(number)

        index = 0
        for bucket in buckets:
            for number in bucket:
                arr[index] = number
                index += 1
        exp *= 10
    return arr

# start_time = time.time()
#
# array = [5, 3, 8, 1, 9, 2]
# result = quick_sort_random(array)
# end_time = time.time()
#
# elapsed_time = end_time - start_time
#
# print(f"Sorted array: {result}")
# print("Elapsed time: ", elapsed_time)

# Afisare timp si rezultate (aka main)
array_dimension = [100, 1000, 5000, 10000, 15000, 25000, 100000, 200000, 1000000]

test_data = [
    {
        "N": n,
        "aleator": [random.randint(0, 100000) for _ in range(n)],
        "sortat": list(range(n)),
        "invers": list(range(n, 0, -1)),
        "constant": [7] * n
    }
    for n in array_dimension
]

array_types = ["aleator", "sortat", "invers", "constant"]

print("Rezulate:")

for test in test_data:
    N = test["N"]
    print(f"N={N}")
    for type in array_types:
        current_array = test[type].copy()
        start_time = time.time()
        radix_sort(current_array)
        end_time = time.time()
        print(f"Timpul este {end_time - start_time}")
