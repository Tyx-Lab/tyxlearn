# Day 02 经典代码练习（2026-12-28）

# ---------- 1. 列表去重，保持原顺序 ----------
num = [3, 1, 2, 3, 1, 4]
list1 = []
for i in num:
    a = i
    if a not in list1:
        list1.append(a)
print(list1)


# ---------- 2. 用循环求最大值和平均值 ----------
nums = [3, 7, 1, 9, 4]
max_num = nums[0]
for num in nums:
    if num > max_num:
        max_num = num
print("最大值是:", max_num)

nums = [3, 7, 1, 9, 4]
sum = 0
for num in nums:
    sum += num
    average = sum / len(nums)
print("平均值是:", average)


# ---------- 3. 反转字符串 / 判断回文 ----------
def reverse():
    str1 = str(input("输入字符串: "))
    print("反转后的字符串为: ", str1[::-1])


def huiwen():
    str1 = str(input("输入字符串: "))
    if str1 == str1[::-1]:
        print("是回文字符串")
    else:
        print("不是回文字符串")


# ---------- 4. 统计出现次数最多的字符 ----------
strs = ['a', 'b', 'a', 'c', 'b', 'b', 'b', 'a']
max_char = 0
max_char_count = 0
for i in strs:
    if strs.count(i) > max_char_count:
        max_char = i
        max_char_count = strs.count(i)
print("出现次数最多的字符串是：", max_char, "出现次数为：", max_char_count)


if __name__ == "__main__":
    huiwen()