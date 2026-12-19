# Erdős #458 · 公开研究档案

**原问题尚未解决。** 此仓库单独发布已筛选的局部成果，不镜像私有仓库或历史。欢迎独立复核；不主张首创。参见 [Erdős Problems #458](https://www.erdosproblems.com/458)。

| 方向 | 材料 | 证据边界 |
|---|---|---|
| 近立方带内的立方与五次幂 | [G18 排除](near-cube/G18.md)、[G19 固定立方类](near-cube/G19.md)、[G20](near-cube/G20.md)、[G21](near-cube/G21.md)、[G24 整数格宽](near-cube/G24.md)、[独立 Fourier 基准](near-cube/fourier-baseline.md) | 解析手证与候选计数；不是全范围零例外，未 Lean 形式化 |
| 双平方窗 | [模 648 局部筛类](twin-square/mod648.md)、[Lean 有限检查](twin-square/TwinAP7.lean)、[非负权低频障碍](twin-square/low-frequency-obstruction.md)、[单侧均方转移](twin-square/one-sided-sampling.md) | 有限检查不保证有素数；均方推论写明 RH 输入 |
| 混合幂构型 | [RH 间距与 abc 的渐近归约](reductions/rh-abc-signatures.md) | 依赖文中外部定理，不是本仓库完整形式化 |
| 有限复算 | [公开阶段进展](computation/finite-recheck.md) | 不是新的验证纪录，不能替代证明 |

Python 脚本依赖 SymPy，只核对恒等式、小例和指数。Lean 文件只验证指定的有限剩余类断言。公开版不包含第三方私有来稿、聊天导出、日志或压缩包。

本仓库发布的原创代码和研究笔记采用 [MIT 许可](LICENSE)；引用的外部材料不在此许可范围内。
