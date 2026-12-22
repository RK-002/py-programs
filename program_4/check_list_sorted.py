# Check Whether a List Is Sorted Using all()
arr = [1, 2, 3, 4, 5]

if all(arr[i] <= arr[i + 1] for i in range(len(arr) - 1)):
    print("Sorted")
else:
    print("Not Sorted")