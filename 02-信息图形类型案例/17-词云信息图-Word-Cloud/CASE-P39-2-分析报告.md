# CASE-P39-2｜Wordle 演讲词频词云分析报告

- **案例作品**：Participatory Visualization with Wordle（论文 Figure 2）
- **作者/时间**：Fernanda B. Viégas、Martin Wattenberg、Jonathan Feinberg；2009
- **归属类型**：词云信息图
- **核心数据逻辑**：编目型；词项作为并列记录，通过词频权重形成视觉层级
- **来源**：[IBM Research 论文记录](https://research.ibm.com/publications/participatory-visualization-with-wordle)；[论文全文/图示入口](https://www.researchgate.net/publication/38015440_Participatory_Visualization_with_Wordle)
- **图像状态**：使用论文来源链接查看 Figure 2；本仓库暂未保存原图及逐词原始数据

## 1. 数据结构
最小观察单位为演讲文本中的词项。对文本进行清洗、分词和词频统计后，形成“词项—出现次数—视觉权重”的记录集合。词项之间是并列关系，词频是附加的定量属性。原始逐词词频表未随本案例归档，因此本库不填写未经核验的具体次数。

## 2. 统计图形应用
主要表现为词频驱动的词云。论文说明Wordle字号与词频相关，适合用来快速识别高频词；但字号、字形面积和视觉显著性并非同一数值概念。没有原始计数表时，不应从图像像素估算精确词频。

## 3. 视觉编码
- **字号**：依据论文说明编码词频。
- **词项**：直接呈现文本分析对象。
- **位置/旋转**：主要服务于空间布局和可读性，不应自动解释为语义关系。
- **颜色**：若无图例，不推断其代表分类或数值。
- **对照布局**：论文图示将Wordle与传统标签云并置，便于比较排布方式。

## 4. 信息框架
推荐的数据处理链为“原始演讲文本—文本清洗—分词与词形归并—词频统计—字号映射—词云排布”。可建档字段包括：term_id、term、frequency、normalized_frequency、font_size、corpus_id、cleaning_rule、source。缺失的原始词频与字号映射参数应明确标注。

## 5. 叙事框架
读者先从字号较大的词发现主题重点，再浏览其他词项，最后回到演讲文本或统计表核实语境。词云适合概览，不应替代精确表格或上下文阅读。

## 6. 信息图形类型学分类
- **主要视觉类型**：词云信息图。
- **主数据逻辑**：编目型。
- **辅助标签**：文本挖掘、词频编码、演讲语料。
- **关键判据**：词项集合构成主体，词频作为词项属性。
- **分类边界**：没有按字母顺序组织检索，不属于字母表型；词云是视觉表现标签，不是独立的数据逻辑类型。

## 可迁移设计方法
在制作定量词云时，应保存原始语料、清洗文本、停用词表、分词结果、词频表和字号映射规则。若要跨文本比较，必须统一语料长度或采用标准化频率，并说明缩放方式。

## 资料与版本
- 论文记录：[IBM Research](https://research.ibm.com/publications/participatory-visualization-with-wordle)
- 论文图示入口：[ResearchGate](https://www.researchgate.net/publication/38015440_Participatory_Visualization_with_Wordle)
- 参考案例仓库：[2580704494/lyj](https://github.com/2580704494/lyj)
- 数据边界：当前没有作者原始逐词计数表，不在本库伪造词频。


## 7. 独立语料统计（2026-12-29）

图示作者上传的论文图注确认，Figure 2 对照的是 Barack Obama 在 2008 年民主党全国代表大会演讲的 Wordle 与传统标签云。为避免虚构论文数据，本次根据 [American Presidency Project 公开演讲转录](https://www.presidency.ucsb.edu/documents/address-accepting-the-presidential-nomination-the-democratic-national-convention-denver)（2008-08-28，正文从开场致辞至结束祝词）单独统计词项，结果见 [基础数据 CSV](CASE-P39-2-基础数据.csv)。这不等于论文作者使用的原始文本版本、停用词过滤或字体参数。

**统计口径**：统一小写；将弯引号归一为直引号；以正则 `[a-z]+(?:'[a-z]+)*` 提取英文词；不合并单复数或词形；剔除含撇号的词和以下自定义停用词。共提取 4667 个词次，过滤后保留 2116 个词次，按出现次数降序、同频按字母排序记录前 25 项，标准化频次 = 词频 / 2116（保留 6 位小数）。字号字段留空；如需生成新的教学词云，需另行明确映射规则。

自定义停用词：

```
a an the and or but if then than as at by for from in into of on onto to up down out off over under with without about after before between through during until upon per is am are was were be been being have has had having do does did doing can could will would shall should may might must not no nor so too very just only also even still yet here there where when why how who whom whose what which that this these those it its i me my mine myself we us our ours ourselves you your yours yourself yourselves he him his himself she her hers herself they them their theirs themselves one ones all any some each every both either neither few many much most more less such other others same own again because while once now s t d m re ve ll don doesn didn won wouldn couldn shouldn isn aren wasn weren ain let
```

论文图示来源：[作者上传的 Figure 2 图注](https://www.researchgate.net/publication/38015440_Participatory_Visualization_with_Wordle)。
