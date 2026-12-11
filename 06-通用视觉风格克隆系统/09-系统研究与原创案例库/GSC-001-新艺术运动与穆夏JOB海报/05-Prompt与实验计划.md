# GSC-001｜Prompt与实验计划

## 主迁移主题：中华茶文化海报

### 英文Prompt
Create a vertical Chinese tea-culture poster inspired by the visual mechanics of Alphonse Mucha's 1896 JOB poster: a central subject integrated with flowing organic arabesque curves, ornamental typography, and a structured decorative frame. Do not reproduce the original woman, cigarette, JOB lettering, or advertisement. Use a restrained vintage color-lithography palette, flat printed color areas, crisp contours, and a balanced hierarchy between subject, title, and ornament.

## 三主题迁移测试矩阵
| 测试编号 | 迁移主题 | 重点验证 |
|---|---|---|
| T1 主测试 | 中华茶文化海报 | 人物/茶器、装饰曲线、标题和边框能否融合 |
| T2 迁移测试 | 城市花卉节庆海报 | 有机曲线能否由花枝/植物承担，且不依赖女性人物 |
| T3 迁移测试 | 博物馆展览宣传海报 | 图文一体化能否适配较多信息，保持阅读层级 |

## 实验步骤
1. 将原始参考作品与本案例档案同时提供给图像模型。
2. 先完成T1基准图，再依次执行T2、T3。
3. 检查五个一致性锚点：线质、色彩体系、光线逻辑、空间处理、细节密度。
4. 检查主题主体、文字准确性、文化/数据事实和锁定约束。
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