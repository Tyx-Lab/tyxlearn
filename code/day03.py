# Day 03 代码练习（2026-12-30）

# 找到出现次数最多的字符串，输出它并输出出现次数
strs = ['a', 'b', 'a', 'c', 'b', 'b', 'b', 'a']
max_char = 0
max_char_count = 0
for i in strs:
    if strs.count(i) > max_char_count:
        max_char = i
        max_char_count = strs.count(i)

print("出现次数最多的字符串是：", max_char, "出现次数为：", max_char_count)


# KV缓存大小计算 层数、头数、头维度、序列长度、批量大小、每个数占几个字节
def KV_cache_MB(layers, kv_heads, head_dim, seq_len, batch, bytes_per):
    hidden_size = kv_heads * head_dim
    layers = layers
    return (layers * hidden_size * seq_len * batch * 2 * bytes_per) / (1024 * 1024)


if __name__ == "__main__":
    a = KV_cache_MB(layers=28, kv_heads=8, head_dim=128, seq_len=2048, batch=1, bytes_per=2)
    print(str(a) + " MB")


# 进阶练习：两数之和（字典一次遍历）
def two_sum(nums, target):
    seen = {}  # 见过的数 -> 下标
    for i in range(len(nums)):
        need = target - nums[i]
        if need in seen:
            return [seen[need], i]
        seen[nums[i]] = i
    return []


nums = [11, 2, 15, 7]
target = 9
print(two_sum(nums, target))