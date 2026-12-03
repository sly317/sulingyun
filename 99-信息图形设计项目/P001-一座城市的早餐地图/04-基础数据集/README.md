# 04｜基础数据集构建

## 核心规则
**一行一条观察、一列一个字段、一个单元格只放一个数据值。**

名义数据、量化数据、图像数据、文本数据均可作为字段，但一个单元格不得混装多个值。多值关系应拆分为独立记录或关联表。

## 建议数据表

### 表A：早餐店基础表（每行一家店）
| 字段名 | 数据类型 | 示例/格式 | 说明 |
|---|---|---|---|
| shop_id | 名义 | S0001 | 唯一编号 |
| shop_name | 文本 | 老街豆浆店 | 店名 |
| address | 文本 | XX路XX号 | 标准地址 |
| longitude | 量化 | 118.123456 | 经度，十进制度 |
| latitude | 量化 | 31.123456 | 纬度，十进制度 |
| price_yuan | 量化 | 12.5 | 人均或单份价格，需统一口径 |
| open_time | 时间 | 06:30 | 营业开始时间 |
| close_time | 时间 | 10:30 | 早餐时段结束时间 |
| photo_path | 图像引用 | images/S0001.jpg | 图片文件路径/资产ID |
| description | 文本 | 现磨豆浆与现包包子 | 单条描述 |
| collected_at | 日期 | 2026-12-03 | 采集日期 |
| source_id | 名义 | SRC001 | 来源编号 |
| verification | 名义 | 已核验 | 核验状态 |

### 表B：店铺—品类关联表（每行一个店铺与一个品类的关系）
shop_id、category_id、主打标记。不要在早餐店表的category字段中写“包子、豆浆、油条”这种多值内容。

### 表C：早餐品类表（每行一个品类）
category_id、category_name、food_region、cooking_method、ingredient、description、photo_path。食材若有多个，应另建“品类—食材”关联表。

### 表D：来源登记表（每行一个来源）
source_id、source_type、source_title、publisher、published_at、url_or_location、accessed_at、license、notes。

## 数据字典与文件
- breakfast_shops.csv
- shop_category.csv
- breakfast_categories.csv
- category_ingredients.csv
- sources.csv
- data_dictionary.md

## 数据检查
检查唯一编号、经纬度范围、价格单位、时间格式、重复记录、空值、图片路径、来源可追溯性和样本覆盖偏差。
