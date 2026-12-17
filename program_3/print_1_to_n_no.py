#Print numbers from 1 to N Using ecursion
def printNumbers(N):
    if N == 0:
        return

    printNumbers(N - 1)
    print(N)