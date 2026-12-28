# Day 02（2026-12-28）

## 论文：Pushing Large Language Models to the 6G Edge: Vision, Challenges, and Opportunities
- 出处：IEEE Communications Magazine, Vol.63 Issue 9, Sep 2025, pp.52-59（SCI 一区）；arXiv:2309.16739
- 云端部署 LLM 的三个问题：响应时间长、带宽成本高、数据隐私风险
- 思路：把 LLM 部署到 6G 移动边缘计算（MEC），做端-边协同
- 边缘训练/推理技术：split learning / split inference、参数高效微调（PEFT/LoRA）、量化、参数共享推理、小模型-大模型协同
- 开放问题：绿色节能、隐私保护
- 思考：4GB 显存本地跑模型时，哪些技术可以借鉴（量化、split inference、小模型协同）

## 计算机网络（中科大郑烇，3.6 拥塞控制原理 / 3.7 TCP 拥塞控制）
- 拥塞的原因：网络核心链路带宽有限、路由器缓存有限、多条流共享资源
- 拥塞的代价：排队时延增大、丢包重传浪费带宽、上游传输被无效消耗
- 拥塞控制两类方法：网络辅助（路由器反馈）、端到端（主机自己判断）
- TCP 拥塞控制：
  - 慢启动（Slow Start）：cwnd 指数增长直到阈值 ssthresh
  - 拥塞避免（Congestion Avoidance）：cwnd 线性增长（AIMD）
  - 快速重传 / 快速恢复：收到 3 个冗余 ACK 时不等待超时，直接重传并减半 cwnd
  - 超时：cwnd 降到 1 并重新慢启动
- 吞吐量近似：吞吐 ≈ MSS × cwnd / RTT
- 与推理优化的联系：多请求共享 GPU 类似多流共享链路，都在吞吐与排队延迟之间做权衡

## 代码任务（Python 经典题，自己写）
1. 列表去重：保持原顺序，不用 set
2. 字符计数：统计字符串中每个字符出现次数，输出出现最多的字符
3. 写 is_palindrome(s) 与 reverse_string(s)，各测 3 组
4. 延迟统计：给定 latencies 列表，返回平均值、最大值、P95
5. 文件读写：把第 4 题结果写入 result.txt 再读出来打印