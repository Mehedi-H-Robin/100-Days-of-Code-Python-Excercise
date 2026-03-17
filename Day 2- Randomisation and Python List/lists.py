nums = [1, 2, 3, 4]

x = 0

for n in nums:
    if nums.count(n) > 1:
        x = x + 1
    else:
        x =x

if x == 0:
    print("false")
else:
    print("true")