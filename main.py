mylist = [12, 34, 2, 5, 7]
n = len(mylist)

for i in range(n):
    print("Pass:", i+1)
    swapped = False
    for j in range(0, n-1):
        if mylist[j] > mylist[j + 1]:
            swapped = True
            temp = mylist[j]
            mylist[j] = mylist[j+1]
            mylist[j+1] = temp
            # mylist[j], mylist[j + 1] = mylist[j + 1], mylist[j]
            print(mylist)

    if not swapped:
        # if we haven't needed to make a single swap, we
        # can just exit the main loop.
        break

print("*" * 20)
