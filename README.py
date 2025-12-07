# A.-Short-Sort
t = int(input())
for _ in range(t):
	n = input()
	if n == "abc" or n == "acb" or n == "bac" or n == "cba":
		print("YES")
	else:
		print("NO")
