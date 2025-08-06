# Input a number
num = int(input("Enter the number: "))
t = num
numLen = 0

# Count how many digits the number has
while t > 0:
    numLen += 1
    t = int(t / 10)

# If number has 4 or more digits
if numLen >= 4:
    half = int(numLen / 2)
    chk = 0
    temp = num
    midOne = 0
    midTwo = 0

    # Loop through digits from right to left
    while temp > 0:
        rem = temp % 10
        if chk == half:
            midOne = rem
        elif chk == (half - 1):
            midTwo = rem
        temp = int(temp / 10)
        chk += 1

    prod = midOne * midTwo

    # Display the result
    print("InProduct of Mid digits (" + str(midOne) + " * " + str(midTwo) + ") = ", prod)
else:
    print("\nIt's not a 4 or more than 4-digit number!")