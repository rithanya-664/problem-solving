# Question: Given a list of integers, create a new list where each element contains the product of all the other elements, excluding the element at that position.

# Input:
# numbers = [1, 2, 3, 4]

# Output:
# [24, 12, 8, 6]

numbers = [1,2,3,4]
product = 1
result = []
for i in range(len(numbers)):
    product = product * numbers[i]
for i in range(len(numbers)):
    a = product//numbers[i]
result.append(a)
print(result)
