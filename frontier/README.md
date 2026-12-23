# 数学前沿与形式化证据索引

2026-12-19 首批。以 [MSC2020](https://msc2020.org/) 为学科骨架；不声称覆盖全部期刊，也不镜像论文全文。

- [期刊目录](journals.tsv)：16 种期刊元数据经 [Crossref REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) 核对。MSC 为本项目的入口标签，00 表示综合，不代表覆盖全学科。条目以 ISSN 为键；后续用 DOI 去重、与出版商对读，并以各学科和遗漏领域推进覆盖。
- [OpenAI Lean 目录](openai-lean.tsv)：293 条索引。上游固定版本 [formalization.yaml](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/formalization.yaml) 原有 200 条来源和 293 条主结果记录，计数口径不同。这里只列声明、文件和复核配置，不把「列入目录」等同于「已独立通过」。上游整体 review 字段为 unchecked。OpenAI 初发的 722 是手稿数，不是 Lean 全证数。
- [核验案例](verification-cases.md)：分开记录原作者形式化、外部核验、目标语义与我们是否实际跑过。

## 收录规则

论文的预印本、DOI 发表和更正状态，与证明的源码、构建、内核重放、公理依赖、原文语义对应分开。只有保存核验者、准确声明、固定提交、Lean 版本与日志的记录才提升核验级别；额外公理、未核项目、缺失数据和版本差异都保留。上游源及分发遵从其条款，只分享自制索引和来源链接。

## 第二批：定理级入库

- [6 种新期刊入口](journals-20261219-expansion.tsv)：几何拓扑、逻辑、PDE、数值分析、UQ 等。
- [定理级核验、待审清单与开题前查重](theorem-intake-20261219.md)：分开列已有形式化、手审通过、外部计算和待审候选。

## 后续批次
- [2026-12-20：期刊与 Szemerédi 正则性引理](intake-20261220.md)
- [2026-12-21：优化计算期刊与 OpenAI 386 的核验范围](intake-20261221.md)
- [2026-12-22：范畴、算子、几何分析与 Yoneda 证据](intake-20261222.md)
- [2026-12-23：算法、博弈论、信息论与 Howard 价值唯一性](intake-20261223.md)
