# Task 1

# def remove_adjacent(nums):
#     result = []
#
#     for num in nums:
#         if not result or result[-1] != num:
#             result.append(num)
#
#     return result
#
# print(remove_adjacent([1, 2, 2, 3, 3]))


# Task 2

# def combine_strings(a, b):
#     a_mid = (len(a) + 1) 
#     b_mid = (len(b) + 1)
#
#     a_front = a[:a_mid]
#     a_back = a[a_mid:]
#
#     b_front = b[:b_mid]
#     b_back = b[b_mid:]
#
#     return a_front + b_front + a_back + b_back
#
# print(combine_strings("abcde", "xyz"))


# Task 3

# def all_different(numbers):
#     return len(numbers) == len(set(numbers))
#
# print(all_different([1, 5, 7, 9]))
# print(all_different([2, 4, 5, 5, 7, 9]))


# Task 4

# def bubble_sort(arr):
#     n = len(arr)
#
#     for i in range(n):
#         for j in range(n - 1 - i):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#
#     return arr
#
# numbers = [5, 3, 8, 1, 2]
# print(bubble_sort(numbers))


# Task 5

# import random
#
# while True:
#
#     secret = random.randint(1, 100)
#     tries = 10
#     entered_numbers = []
#
#     while tries > 0:
#
#         guess = int(input("Enter a number from 1 to 100: "))
#
#         if guess < 1 or guess > 100:
#             print("Number out of range")
#             continue
#
#         if guess in entered_numbers:
#             print("You entered this number before")
#             continue
#
#         entered_numbers.append(guess)
#         tries -= 1
#
#         if guess == secret:
#             print("Congratulations!")
#
#             if tries > 0:
#                 secret = random.randint(1, 100)
#                 entered_numbers = []
#                 print("New random number generated")
#                 continue
#
#         elif guess < secret:
#             print("Too small")
#
#         else:
#             print("Too big")
#
#         print("Remaining tries:", tries)
#
#     answer = input("Play again? (y/n): ")
#
#     if answer.lower() != "y":
#         break