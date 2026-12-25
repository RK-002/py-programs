#2. Write a program to accept array elements from user and write a quick sort function to sort the array elements
partitions = 0
swaps = 0

def quick_sort(arr, low, high):

    global partitions, swaps

    if low < high:

        partitions += 1

        pivot = arr[high]
        i = low - 1

        for j in range(low, high):

            if arr[j] < pivot:

                i += 1

                arr[i], arr[j] = arr[j], arr[i]
                swaps += 1

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        swaps += 1

        pos = i + 1

        quick_sort(arr, low, pos - 1)
        quick_sort(arr, pos + 1, high)


arr = list(map(int, input("Enter array elements: ").split()))

quick_sort(arr, 0, len(arr) - 1)

print("Sorted Array:", arr)
print("Number of Partitions:", partitions)
print("Number of Swaps:", swaps)

