# Day 03（2026-12-30）

## 代码练习
- 字符计数：用 `strs.count()` 打擂台，输出出现次数最多的字符（`b`，4 次）；缺点是重复调用 `.count()`，复杂度 O(n²)，可改字典一次遍历。
- KV cache 大小计算：Qwen3-1.7B（28 层、8 个 KV 头、head_dim=128），seq_len=2048、batch=1、FP16（2 字节）→ **224 MB**。
  - 公式：`2 × layers × batch × seq_len × kv_heads × head_dim × bytes_per / 1024²`
- 进阶练习·两数之和：字典一次遍历，`seen` 记录“见过的数 → 下标”，对每个 `nums[i]` 查 `target - nums[i]` 是否在 `seen` 中，命中则返回 `[seen[need], i]`，否则把当前数存进 `seen`。示例 `nums=[11, 2, 15, 7]`、`target=9` 返回 `[1, 3]`（2 + 7 = 9），时间复杂度 O(n)。

## Prefix Cache 实验（llama.cpp）
- 说明：`code/bench_prefix.py` 由 AI 辅助编写，用户负责运行、调试与实验数据记录。
- 环境：Qwen3-1.7B-Q4_0，RTX 3050 4GB，本地 llama-server；输入约 3872 token（同一段长 prompt）；`max_tokens=16`、`temperature=0`；每次运行前重启 llama-server 清空 KV cache。
- 方法：同一长 prompt 连续流式请求 3 次，记录每次 TTFT；再发一次非流式请求读取服务器返回的 `timings`。
- 原始数据：`code/prefix_cache_result.csv`

| run | cold_ttft (s) | second_ttft (s) | third_ttft (s) | cache_n | prompt_n |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.889 | 0.091 | 0.092 | 3871 | 1 |
| 2 | 0.845 | 0.078 | 0.075 | 3871 | 1 |
| 3 | 0.898 | 0.078 | 0.065 | 3871 | 1 |

- 均值：冷请求 0.877s，第二次 0.082s，第三次 0.077s。

### 三行结论
1. 在约 3872 token 输入下，冷启动平均 TTFT 为 0.877s；prefix cache 命中后降至 0.082s，降低 90.6%，第三次稳定在 0.077s（降低 91.2%）。
2. 热请求返回 `cache_n=3871`、`prompt_n=1`，约 99.97% 的输入 KV 被复用，说明 prefix cache 避免了重复的 prefill 计算。
3. 输出解码速度维持在 92–95 tok/s，基本不变，说明 prefix cache 主要优化首 token 延迟 TTFT，而不是持续生成吞吐。

## 计算机网络：可靠数据传输（GBN 与 SR）
- **GBN（Go-Back-N，回退 N 步）**：发送窗口大小 N，可连续发送多个分组；只为最早未确认分组设 1 个计时器；接收窗口为 1，只按序接收；收到失序分组直接丢弃，并重复发送最后一个按序正确分组的累计 ACK；超时后从最早未确认分组开始，重传所有已发送未确认分组。
- **SR（Selective Repeat，选择重传）**：发送窗口和接收窗口均为 N；接收方可缓存失序分组，并对每个正确收到的分组单独回 ACK；当窗口下沿分组收到后，把缓存中连续按序的分组一起交付上层并滑动窗口；发送方为每个未确认分组单独计时，超时只重传该分组。
- 序号空间：GBN ≥ N+1，SR ≥ 2N。

## 论文
- 今日论文未细读，按约定暂不放入项目笔记。
