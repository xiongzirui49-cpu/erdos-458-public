# #458 | 连续均方到平方窗：单侧、对数平方例外集
2026-12-19 17:11。条件推论（假设 RH）；非首次性声明，不是逐窗正性。

取 R≥2，δ=1/(4R)，ϑ(t)=Σ_{p≤t}log p。Saffari–Vaughan, On the fractional parts of x/n and related sequences II, Lemma 5 (6.4)，在 RH 下一致给出
\[
\int_X^{2X}|\vartheta((1+\delta)u)-\vartheta(u)-\delta u|^2\,du
\ll \delta X^2\log^2(2/\delta),\qquad X\ge4,\ 0<\delta\le1 .
\]
原文 https://www.numdam.org/item/AIF_1977__27_2_1_0.pdf 。直接用乘法窗口 (6.4)，不依赖固定加法窗印刷式 (6.20)。

对整数 R≤r≤2R 令 J_r=[r²,r²+R]。这些段互不重叠，因为相邻平方相距 2r+1>R；都包含于 [R²,8R²]。对于 u∈J_r，
- δu≥R/4；
- (1+δ)u≤r²+R+(4R²+R)/(4R)=r²+2R+1/4<(r+2)²。
故小窗口 (u,(1+δ)u] 完全位于 I_r=(r²,(r+2)²) 内。若 I_r 无素数，则整个 J_r 上 ϑ 增量为零，因此单个坏中心至少贡献 R³/16 的均方。
对 [R²,8R²] 上三个倍增块套 (6.4)，总积分 ≪R³(log R)²，由不交性得 [R,2R] 中坏中心数 ≪(log R)²。这对所有整数中心成立，并非借助孪生结构；对孪生子族自然也成立。按倍增块求和得 r≤R 的较粗总界 O((log R)³)。

更贴合 T3 的版本：W(r)=ψ((r+2)²−1)−ψ(r²)。若 W(r)≤R/8，子窗口的 ϑ 增量至多 R/8，均方贡献至少 R³/64，故这样的中心依然只有 O((log R)²)。由于 T3 的污染阈值为 o(R)，大 R 时该充分判据失败的孪生中心也包含在此小集合中。

这不是把连续均方直接经 dx=2r dr 换成全量离散均方。只利用坏事件在一段互不相交的连续区间上持续。不可把界解释成零例外，也不能称已处理最后这些中心。下一步需要在这比一般孪生中心更稀疏的失败候选中引入额外算术约束；继续改善平均值本身不能保证逐点。纯手证，不报备、不提交。

前作：Aeronix-Liu 的 [PsiContinuousSquareWindowTransfer](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/b170ac056f8265b17032aa796e2fc916998e0c67) 已形式化短平方窗的同类转移机制；这里是不同窗口的独立改写，不主张首次发现。
