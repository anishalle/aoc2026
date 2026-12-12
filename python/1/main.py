
# 57
# 57
# 55
# 57
# 76
# 78
# 57
# 45
# 43
# 78
# 43
# 76
# 43
# 78
# 57
# 45
# 57
# 76
# 43
# 43
# 76

from collections import Counter

def main():
    with open("actual.txt") as f:
        nums = f.readlines()

    nums = [int(x) for x in nums]
    c = Counter(nums)
    res = sorted(c.keys(), reverse=True, key=lambda x: c[x])[-3:]
    print(res)
    res_int = 1
    for y in res:
        res_int *= y
    print(res_int)



if __name__ == "__main__":
    main()
