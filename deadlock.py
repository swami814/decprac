a = [
    [0, 1, 0, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 0, 1, 1],
    [1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
]

flag = 0
end = 5


def aman(a, i, k):
    global flag

    for x in range(end):
        if a[k][x] == 1:
            print(f"S{k+1} ==> S{x+1} ({i+1}, {k+1}, {x+1})")

            if i == x:
                print(f"S{x+1} DEADLOCK DETECTED")
                flag = 1
                return

            aman(a, i, x)

            if flag == 1:
                return


i = int(input("Enter Initiator Site No.: "))
i = i - 1

print()
aman(a, i, i)

if flag == 0:
    print("\nNO DEADLOCK DETECTED")