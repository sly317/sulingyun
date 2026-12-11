# 01-JSON档案结构规范

## 1. 设计目标

JSON 风格档案应同时满足人工可读、程序可解析、来源可追溯、版本可管理和下游可编译。字段名称使用稳定的英文 snake_case；文档说明使用中文。日期使用 ISO 8601 格式，时间统一采用带时区的时间戳或日期。

## 2. 顶层结构

每份档案必须包含以下顶层字段：

| 字段 | 类型 | 必填 | 说明 |
|---|---|---:|---|
| schema_version | string | 是 | 档案结构规范版本 |
| profile_id | string | 是 | 风格档案唯一编号 |
| profile_name | string | 是 | 档案名称 |
| profile_version | string | 是 | 档案内容版本 |
| status | string | 是 | draft/review/approved/deprecated |
| metadata | object | 是 | 来源、作者、日期、语言等元数据 |
| source | object | 是 | 参考样本及分析报告来源 |
| analysis_policy | object | 是 | 证据分类与置信度规则 |
| dimensions | object | 是 | 16 维度分析结果 |
| style_rules | array | 是 | 可执行的风格规则 |
| constraints | object | 是 | 全局保留项、禁止项与可变项 |
| exclusions | array | 是 | 不应被误认为风格特征的内容 |
| change_log | array | 是 | 档案变更记录 |

## 3. 标识与命名

- `profile_id`：建议使用 `STYLE-0001` 格式；一经分配不得因改名而改变。
- `reference_id`：关联样本库编号，例如 `REF-0001`。
- `profile_version`：采用语义化版本 `MAJOR.MINOR.PATCH`。
- `schema_version`：表示 JSON 结构规范版本，与档案内容版本分开管理。
- 字段名不得因单个案例的特殊需求随意改名；新增字段应先更新规范。

## 4. 证据与结论分类

每个维度条目至少包含：

- `status`：`observed`、`inferred`、`not_applicable` 或 `insufficient_evidence`。
- `observation`：可直接从样本中描述的视觉事实。
- `interpretation`：分析者对事实的解释；没有推断时使用空字符串。
- `evidence`：证据列表，记录图像区域、页码、对象或截图编号。
- `confidence`：0 到 1 的数值；证据不足时不得给出虚假的高置信度。
- `transfer_guidance`：迁移到新主题时如何保留或调整该特征。

来源类型统一使用：
- `observation`：直接观察事实。
- `inference`：基于观察的分析推断。
- `user_requirement`：用户明确提出的要求。
- `design_choice`：后续设计阶段主动做出的选择。

不得将推断写成观察事实，也不得将用户要求伪装成参考图原有特征。

## 5. 规则与约束

`style_rules` 中的规则应使用稳定的 `rule_id`，并标明类别、优先级、适用条件、执行说明和来源维度。全局约束放入 `constraints`，不要把某个实验的临时要求写成永久风格规则。

## 6. 数据格式约束

- JSON 必须使用双引号，不允许注释、尾随逗号或未定义值。
- 无数据使用 `null`、空数组或空字符串，并遵守字段语义；不得用字符串 `"N/A"` 代替所有缺失值。
- 数值字段使用数值类型，不把置信度、比例等写成带百分号的字符串。
- 颜色值优先使用 HEX；同时记录颜色角色，如 `background`、`primary`、`accent`。
- 尺寸、比例和角度应注明单位或采用字段名明确单位。
- 数组顺序仅在字段定义明确要求时具有语义。

## 7. 质量检查清单

- [ ] 唯一编号和版本字段齐全。
- [ ] 来源样本和分析报告可以追溯。
- [ ] 16 个维度字段完整存在；不适用项明确标记。
- [ ] 观察、推断、用户要求和设计选择已区分。
- [ ] 每条正式规则有 ID、类别、优先级和来源。
- [ ] 临时实验结果未写入原始档案。
- [ ] JSON 语法有效，字段类型符合规范。
