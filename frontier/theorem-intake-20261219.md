# 定理级入库与开题前查重 · 2026-12-19 批
此次扩展数论、加法组合、离散几何、凝聚数学、逻辑与拓扑，并加入数值分析、UQ、PDE 的出版商期刊入口。ISSN/MSC 是检索入口，不是质量评级。只收公开出处和自行撰写的核验说明。

## 结果按证据分流
- **可调用 · 已有形式化**：引用具体声明与版本，核对与原文相同的对象、量词、边界、假设；注明上游是否重放、我们是否重跑。额外公理或外部计算仍是依赖，不能升级为无条件证明。Lean、HOL Light、Isabelle 分开写；非 Lean 不能标 Lean。
- **可调用 · 手审**：没有形式化时，实际通读所收录的具体命题及证明，核对引用输入或把它们标成假设。记录检查范围、复算、未复核的输入。只看摘要或通过测试不能算手审。
- **待审候选**：只有摘要、证明仍有缺口、版本矛盾，或只审了局部。不得被研究 agent 当作已证定理调用。正式发表与核验状态分别记录。
- **开题前**：冻结 claim_id 与量词。追原论文、逐条声明、预印本后继、已知反例；按「同结论／已有定理蕴含／范围延伸／不同假设或方法／未找到」标记。Lean 通过不证明首创。发现重合后保留真正新增的量词、常数或更强的证明条件。

## 本批接入
| 对象 | 已接入范围与出处 | 不能直接采用的部分 |
|---|---|---|
| Zhu，Erdős #458，MSC 11 | [原文 v1](https://aixiv.online/abs/2611.00013)，[上游核验清单](https://github.com/bmryggdrasil/erdos458-lean/blob/main/VERIFICATION.md)（上游 Lean 4.35.0）。按上游核验记录采用 `L_pred_eq`、`gapIneq_iff`、`WB_of_statement`、`Consec.odd_ge_11_or_235`；未在此批独立重放 | 不把 §4 的完整渐近计数、假设 abc 的定理或大型有限计算标成无条件 Lean 定理 |
| Gowers–Green–Manners–Tao，MSC 05/11 | [Annals 正式发表](https://doi.org/10.4007/annals.2025.201.2.5)；[PFR 项目](https://teorth.github.io/pfr/)已报告完成特征 2 指数 12 主定理与指数 11 阶段。指数 12 口径：非空 A、倍增常数 K，至多 2K^12 个陪集，子空间大小至多 A 的元素个数。不在本批重跑 | 不把指数 9、有界挠版本或全整数版本从项目整体自动提升；需分条核对声明和提交 |
| Clausen–Scholze，MSC 18/46 | [项目原始声明](https://github.com/leanprover-community/lean-liquid/blob/master/src/liquid.lean) 的 `liquid_tensor_experiment`，对应 [blueprint](https://leanprover-community.github.io/liquid/)；历史 Lean 项目，不是 Lean 4 盲移植 | 不外推到全部凝聚或解析几何 |
| Hales 等，MSC 52 | [Flyspeck 正式论文](https://doi.org/10.1017/fmp.2017.1)；[公开项目](https://github.com/flyspeck/flyspeck)；正式发表的 HOL Light + Isabelle 形式化，期刊 5 (2017), e2 | 这里未独立重放，且不能称为 Lean |
| Zhu 命题 4.2 的高指数计数子步骤，MSC 11 | **本批手审通过的拆出命题**：仅计左端 p≤X 且开间隔含某个指数 e≥11 的素数幂。由 Bertrand，q<2p≤2X；每个间隔取最小满足条件的幂，互不相交保证单射。e=11 的数目 ≤π((2X)^(1/11))；e≥12 的合计 ≤(2X)^(1/12) log₂(2X)，由 Chebyshev 上界得 O(X^(1/11)/log X)。[原文 §4](https://aixiv.online/pdf/2611.00013#page=7) | 只入库该子命题。未重证大素数间隔估计，也未把命题 4.2 的全部剩余项当作本次手审通过 |
| Sorenson–Webster，MSC 11 | [发表版](https://doi.org/10.1007/s40993-024-00589-4)记录有限 Oppermann 核验 n≤7.05×10^13。手审逻辑：它覆盖相应的整数平方间隔，因此也可给落在此范围内的相邻素数平方提供分隔素数 | 未重跑数值核验；不能推出 #458 的全部有限分支 |
| Wang（2612.05113、2612.07107） | [全局计数预印本](https://aixiv.online/abs/2612.05113)、[固定间隔预印本](https://aixiv.online/abs/2612.07107)列为优先查重候选 | 未完整复核局部高度引理或纯三次域下降，不作为可信证明输入；固定 gap≤106 与增长窗口不可混用 |

## 下一批
期刊 DOI 与公开形式化项目双向搜；对未经核验论文先选择可封闭的引理，留具体审读页码和首个缺口。检查新 DOI、预印本版本和勘误，再决定是否提升证据级别。覆盖按 MSC 的空白分支扩展，分批进行。
