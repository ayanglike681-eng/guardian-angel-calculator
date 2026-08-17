# 守护天使仪式生成器

Flask 单页应用。输入一个名字，按古典「元素之数」表（Agrippa 64×26 表）逐字符求和，再经希伯来数字转换，输出对应的守护天使名字、力量名字、四字神名、七大行星守护名和一份仪式文本。

> 本仓库已被 [guardian-angel-calculator-v2](https://github.com/ayanglike681-eng/guardian-angel-calculator-v2) 取代，归档只读。v2 在相同核心算法上重写了前后端，并新增中文名计算。

## 计算流程

1. 名字转大写，逐字符按 64×26 元素表求和
2. 结果减 31（EL），数值转英文单词，再还原成数字分量
3. 数字分量映射为希伯来字母，末尾加 `אל`（EL）
4. 由结果推导：22 个力量名字（希伯来移位序列）、四字神名、七大行星守护名
5. 生成完整仪式文本

## 本地运行

```bash
pip install -r requirements.txt
python app.py
```

浏览器打开 http://localhost:5000。

## 目录结构

```
app.py                 Flask 入口（/generate 接口）
calculator_core.py     核心计算：元素表求和、希伯来转换、四字神名、力量名字
hebrew_shifter.py      希伯来字母移位与拉丁转写
planetary_converter.py 七行星行表与名字转换
ritual_generator.py    仪式文本生成
templates/index.html   单页界面
```

## 部署

Procfile 已配好 gunicorn，可直接部署到 Heroku 等平台。
