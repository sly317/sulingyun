# GSC-002｜Prompt与实验计划

## 主迁移主题：城市公共交通信息海报

### 英文Prompt
Design a vertical urban public-transit information poster using the visual mechanics of Kandinsky's 1923 Bauhaus exhibition postcard as a single-work reference: asymmetrical geometric balance, intersecting straight and curved black lines, a restrained palette on a warm off-white ground, strong colored geometric masses, and typography integrated into the composition. Preserve actual route topology and supplied station names; do not invent text or randomize the network.

## 三主题迁移测试矩阵
| 测试编号 | 迁移主题 | 重点验证 |
|---|---|---|
| T1 主测试 | 城市公共交通信息海报 | 几何形体、路线拓扑、节点和文字能否共构 |
| T2 迁移测试 | 科学展览信息海报 | 抽象形体能否组织复杂知识层级和图文关系 |
| T3 迁移测试 | 音乐节活动海报 | 非对称平衡、形体节奏和文字层级能否适配情绪化主题 |

## 实验步骤
1. 将原始参考作品与本案例档案同时提供给图像模型。
2. 先完成T1基准图，再依次执行T2、T3。
3. 检查五个一致性锚点：线质、色彩体系、光线逻辑、空间处理、细节密度。
4. 检查文字准确性、路线/数据关系、阅读顺序和锁定约束。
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