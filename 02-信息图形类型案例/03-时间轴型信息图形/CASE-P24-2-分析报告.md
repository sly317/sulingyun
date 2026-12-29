# CASE-P24-2｜PlayStation 三十年演变分析报告

- **案例作品**：Three Decades of PlayStation Evolution
- **归属类型**：时间轴型信息图形
- **核心数据逻辑**：编年型；年份与产品节点的先后关系构成主线
- **来源**：[SCMP 原作图像](https://multimedia.scmp.com/culture/article/SCMP-printed-graphics-memory/img/graphics/playstation.jpg)；[作品页面](https://multimedia.scmp.com/culture/article/SCMP-printed-graphics-memory/lonelyGraphics/202411A354.html)
- **作者/时间**：图集署名 Victor Sanjinez；图集列示 2024 年
- **图像状态**：暂以原作图像链接作为查看入口，未复制到仓库

## 1. 数据结构
最小观察单位为产品世代、硬件产品或重要发布节点。每个节点与年份关联，节点之间形成先后顺序。可抽象为“产品节点—年份—产品系列—关键特征—说明”。本案以时间顺序组织产品演变，因此主数据逻辑为编年型。

## 2. 统计图形应用
主要图形是事件时间轴，而非标准统计图。时间轴用于呈现产品出现的先后；除非原图明确提供等距刻度，否则不能将节点之间的视觉距离直接解释为真实年份间隔，也不能推断销量或市场份额。

## 3. 视觉编码
- **主轴/路径**：建立连续的时间阅读方向。
- **节点**：标记产品或世代。
- **年份文字**：提供时间定位。
- **产品插画**：帮助辨认不同硬件形态。
- **色彩与字号**：建立标题、年份和说明的层级。
产品插画大小不应被误读为销量、性能或市场占有率。

## 4. 信息框架
建议采用“总标题—时间主轴—年代节点—产品图像—特征说明”的结构。数据整理字段可包括：event_id、year、product_name、generation、category、feature_note、source。年份和产品型号应以可靠来源逐项核验。

## 5. 叙事框架
读者先理解主题是PlayStation产品演变，再沿时间轴从早期节点向后阅读；每个节点通过产品图像和简短说明展示该阶段变化。叙事重点是连续演进，而非产品之间的定量比较。

## 6. 信息图形类型学分类
- **主要视觉类型**：时间轴型。
- **主数据逻辑**：编年型。
- **辅助标签**：产品演变、硬件插画、年代节点。
- **关键判据**：年份先后关系决定信息组织顺序。
- **分类边界**：出现多个产品不等于编目型；只有当分类/集合关系取代时间先后成为主结构时，才考虑编目型。

## 可迁移设计方法
产品发展史适合采用时间轴，但应先核实产品发布年份和世代关系，再决定时间轴是否按比例绘制。若节点间距仅用于版面排布，应明确其非比例属性。

## 资料与版本
- 原图：[PlayStation Evolution](https://multimedia.scmp.com/culture/article/SCMP-printed-graphics-memory/img/graphics/playstation.jpg)
- 作品页：[SCMP 作品页面](https://multimedia.scmp.com/culture/article/SCMP-printed-graphics-memory/lonelyGraphics/202411A354.html)
- 参考案例仓库：[2580704494/lyj](https://github.com/2580704494/lyj)
- 本报告依据公开图像进行视觉分析，不构成对完整产品年表的独立考证。


## 7. 基础数据补录（2026-12-29）

[基础数据 CSV](CASE-P24-2-基础数据.csv) 补录 Sony Interactive Entertainment 官方历史年表中的初代至 PS5 五个家用主机世代。统一采用产品首次商业发行年份，并附地区、日期和特征；PS4 首发在北美，不能误写为 2013 年日本首发。数据为独立核实的背景资料，非 SCMP 完整原图节点清单，不包含全部掌机、VR、改款或销量。按年间隔绘制时使用实际年份差。

来源：[初代](https://www.playstation.com/ja-jp/playstation-history/1994-ps-one/)｜[PS2](https://www.playstation.com/en-us/playstation-history/2000-ps2-psp/)｜[PS3](https://www.playstation.com/en-us/playstation-history/2007-ps3-ps-vita/)｜[PS4](https://www.playstation.com/en-us/playstation-history/2013-ps4-ps-vr/)｜[PS5](https://www.playstation.com/en-us/playstation-history/2020-ps5-ps-vr2/)。
