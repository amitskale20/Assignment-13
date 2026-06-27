#Program 3: Perfect Number Check

def Perfect(no):
    total = 0

    for i in range(1, no):
        if no % i == 0:
            total += i

    if total == no:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

num = int(input("Enter a number: "))
Perfect(num)