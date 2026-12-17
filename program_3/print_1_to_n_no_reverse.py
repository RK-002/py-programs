#Print Numbers from N to 1 (Reverse Order) Using recursion
def printReverse(N):
    if N == 0:
        return

    print(N)
    printReverse(N - 1)