def fact(n):
    if n == 0:
        return 1
    return n * fact(n - 1)

print(fact(5))
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(7))
def sum_num(n):
    if n == 0:
        return 0
    return n + sum_num(n - 1)

print(sum_num(10))
def power(a, b):
    if b == 0:
        return 1
    return a * power(a, b - 1)

print(power(2, 4))
def reverse(s):
    if len(s) == 0:
        return s
    return reverse(s[1:]) + s[0]

print(reverse("python"))
def count(n):
    if n == 0:
        return
    print(n)
    count(n - 1)

count(5)
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

print(gcd(12, 18))
def palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return palindrome(s[1:-1])

print(palindrome("madam"))
def multiply(a, b):
    if b == 0:
        return 0
    return a + multiply(a, b - 1)

print(multiply(4, 3))
def decimal_to_binary(n):
    if n == 0:
        return ""
    return decimal_to_binary(n // 2) + str(n % 2)

print(decimal_to_binary(10))
def digit_sum(n):
    if n == 0:
        return 0
    return n % 10 + digit_sum(n // 10)

print(digit_sum(1234))
def max_list(lst):
    if len(lst) == 1:
        return lst[0]
    return max(lst[0], max_list(lst[1:]))

print(max_list([2, 8, 1, 9, 3]))
def min_list(lst):
    if len(lst) == 1:
        return lst[0]
    return min(lst[0], min_list(lst[1:]))

print(min_list([2, 8, 1, 9, 3]))
def length(s):
    if s == "":
        return 0
    return 1 + length(s[1:])

print(length("hello"))
def even_sum(n):
    if n == 0:
        return 0
    if n % 2 == 0:
        return n + even_sum(n - 1)
    return even_sum(n - 1)

print(even_sum(10))
def odd_sum(n):
    if n == 0:
        return 0
    if n % 2 != 0:
        return n + odd_sum(n - 1)
    return odd_sum(n - 1)

print(odd_sum(10))
def tower(n, s, h, d):
    if n == 1:
        print(s, "->", d)
        return
    tower(n - 1, s, d, h)
    print(s, "->", d)
    tower(n - 1, h, s, d)

tower(3, "A", "B", "C")
def search(lst, x, i=0):
    if i == len(lst):
        return -1
    if lst[i] == x:
        return i
    return search(lst, x, i + 1)

print(search([1, 2, 3, 4], 3))
def print_array(arr, i=0):
    if i == len(arr):
        return
    print(arr[i])
    print_array(arr, i + 1)

print_array([10, 20, 30])
def count_digits(n):
    if n == 0:
        return 0
    return 1 + count_digits(n // 10)

print(count_digits(98765))
