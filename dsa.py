import math
from ftplib import print_line


def diglen(number):
    count = 0
    while number != 0:
        number = (int)(number / 10)
        count = count + 1
    return count


# 123
def reversedigits(number):
    if number < 10:
        return number
    digit = (int)(number % 10)
    number = (int)(number / 10)
    return digit * math.pow(10, diglen(number)) + reversedigits(number)


# 1001
def numberofzero(num):
    if num < 10 and num > 0:
        return 0
    elif num == 0:
        return 1

    digit = num % 10
    true = 0
    if digit == 0:
        true = 1

    num = (int)(num / 10)
    return true + numberofzero(num)


def checksorted(array, index):
    if index == len(array) - 1:
        return "sorted"
    if array[index] < array[index + 1]:
        return checksorted(array, index + 1)
    else:
        return "unsorted"


def linear_searach(array, target, i):
    if array[i] == target and i < len(array):
        return i
    else:
        if i == len(array)-1:
            return -1
        else:
            return linear_searach(array, target, i + 1)


def printpattern(num):
    if num == 1:
        print("*",end="")
        return
    for i  in range (0,num):
        print("*",end="")
    print()
    printpattern(num-1)




