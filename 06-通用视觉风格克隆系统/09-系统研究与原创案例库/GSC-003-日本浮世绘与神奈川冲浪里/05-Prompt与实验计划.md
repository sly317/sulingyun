# GSC-003｜Prompt与实验计划

## 主迁移主题：汪满田鱼灯文化海报

### 英文Prompt
Create a vertical cultural poster about Wangmantian fish lanterns, translating the visual mechanics of Hokusai's Under the Wave off Kanagawa: crisp woodblock-print contours, flat layered color areas, rhythmic sweeping curves, compressed space, and strong scale contrast between a large foreground fish lantern and smaller supporting figures or distant village architecture. Preserve the authentic fish-lantern structure from the supplied reference. Do not include Hokusai's wave, boats, or Mount Fuji.

## 三主题迁移测试矩阵
| 测试编号 | 迁移主题 | 重点验证 |
|---|---|---|
| T1 主测试 | 汪满田鱼灯文化海报 | 版画曲线、尺度对照能否保留鱼灯结构准确性 |
| T2 迁移测试 | 中国传统节庆巡游海报 | 多主体队列、动态路径和远景地标能否保持空间层级 |
| T3 迁移测试 | 山水自然主题海报 | 非海浪主体能否使用压缩空间、平面套色和远景锚点 |

## 实验步骤
1. 将原始参考作品与本案例档案同时提供给图像模型。
2. 先完成T1基准图，再依次执行T2、T3。
3. 检查五个一致性锚点：线质、色彩体系、光线逻辑、空间处理、细节密度。
4. 检查鱼灯结构、文化事实、主体数量、文字准确性和锁定约束。
5. 每轮只调整一个主要变量，并记录Prompt版本、后端和结果。

## 六维验收状态
| 维度 | 当前状态 |
|---|---|
| 风格保持 | not_generated |
| 内容符合 | not_generated |
| 锁定保持 | not_generated |
| 图文结构 | not_generated |
| 技术交付 | not_generated |
| 系列一致性 | not_applicable |

**限制：** 本案例尚无模型生成结果，不得填写“克隆成功”“风格已验证”或虚构评估分数。