# 00｜通用JSON提示词结构

## 1. 设计原则
JSON用于把提示词拆分为稳定字段，便于编辑、复用和程序化检查。以下结构是本仓库的通用模板，不是所有图像模型的官方API格式。实际调用时应按所用工具的输入规范转换。

## 2. 字段分层
- project：项目编号、任务名称、版本。
- style_profile：风格档案ID和版本。
- subject：主体与对象信息。
- scene：场景、环境和背景。
- composition：画幅、构图、主体位置和阅读顺序。
- visual_language：形态、色彩、材质、光影、字体和图形语言。
- content：文字、数据、标签及准确性要求。
- constraints：必须保留、允许变化和禁止项。
- output：比例、分辨率、格式和可编辑要求。
- evaluation：需要检查的质量维度。

## 3. 通用JSON示例
{
  "project": {
    "project_id": "P001",
    "task": "infographic_style_experiment",
    "version": "v01"
  },
  "style_profile": {
    "style_id": "STYLE-001",
    "style_version": "v01",
    "reference_samples": ["REF-001"],
    "confidence_note": "Replace with verified style profile"
  },
  "subject": {
    "main_subject": "Describe the subject",
    "objects": [],
    "actions": [],
    "attributes": []
  },
  "scene": {
    "environment": "Describe the environment",
    "background": "Describe the background",
    "time_and_mood": "Describe if relevant"
  },
  "composition": {
    "aspect_ratio": "4:5",
    "layout": "Describe layout",
    "focal_point": "Main subject",
    "reading_order": ["title", "main_visual", "supporting_information"]
  },
  "visual_language": {
    "shape_language": "Describe verified shapes",
    "palette": {
      "primary": [],
      "secondary": [],
      "accent": [],
      "background": []
    },
    "line_and_edge": "Describe line weight and edge treatment",
    "material_and_texture": "Describe surface and texture",
    "lighting": "Describe lighting",
    "typography": "Describe type hierarchy and font character"
  },
  "content": {
    "title": "Insert exact title",
    "body_text": [],
    "data_labels": [],
    "source_note": "Insert source if applicable",
    "text_accuracy": "Preserve supplied wording exactly"
  },
  "constraints": {
    "must_keep": [],
    "may_change": [],
    "avoid": [],
    "negative_prompt": []
  },
  "output": {
    "format": "image",
    "aspect_ratio": "4:5",
    "resolution": "Specify target",
    "editable_requirement": "Specify whether source layers are required"
  },
  "evaluation": {
    "style_consistency": true,
    "subject_accuracy": true,
    "layout_readability": true,
    "text_accuracy": true,
    "artifact_check": true
  }
}

## 4. 使用说明
1. 替换所有示例占位文字，不保留无关字段。
2. 不知道的参数写明unknown或删除，不要猜测精确值。
3. 将参考样本ID与风格档案版本写入提示词。
4. 主题文案、数据和名称按用户提供的内容原样输入。
5. 生成前检查JSON语法；生成后记录模型、日期和输出版本。
6. 若模型不接受JSON，先将JSON字段转换成自然语言提示词，但保留字段层级和约束关系。
