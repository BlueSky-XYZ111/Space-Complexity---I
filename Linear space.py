# I. Space Complexity - ϴ(n),  Auxiliary Space - ϴ(1)

def sum_array(a):
    sum = 0

    for i in a:
        sum = sum + i

    return sum

array1 = [8 , 10 , 3 , 12]
print(sum_array(array1))

# With the size of the array, the space required also increases.

# II. # Space Complexity - ϴ(n),  Auxiliary Space - ϴ(n)

def sum(n):
    if (n<=0):
        return 0
    return n + sum(n-1)

print(sum(5))