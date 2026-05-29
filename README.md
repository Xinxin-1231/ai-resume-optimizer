# 🎯 AI Resume Optimizer | AI简历优化助手

> 一个基于大语言模型的智能简历优化Agent，帮助求职者根据目标岗位JD自动诊断简历问题、生成优化建议、输出可直接使用的改写版本。

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![LLM](https://img.shields.io/badge/LLM-Claude%20%7C%20GPT-orange.svg)](https://www.anthropic.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📌 项目背景

求职季每个学生都面临三个核心痛点：
- **简历不知道怎么写**：经历堆砌，没有STAR结构，没有量化结果
- **不知道自己简历差在哪**：投100份没回音，但不知道问题
- **不会针对JD改简历**：投不同岗位用同一份简历，匹配度极低

市面上简历工具（如超级简历、5星简历）大多停留在"模板美化"层面，**没有解决"内容质量"的核心问题**。本项目尝试用LLM Agent的方式，提供针对性的简历内容诊断和优化。

## ✨ 核心功能

| 功能 | 说明 | 技术实现 |
|------|------|----------|
| 📊 简历诊断 | 从结构、内容、量化、关键词4维度评分 | Prompt链 + 结构化输出 |
| 🎯 JD匹配分析 | 提取JD关键词，匹配简历内容，给出匹配度 | 关键词抽取 + 语义匹配 |
| ✍️ 智能改写 | 针对薄弱点输出STAR法则改写建议 | Few-shot Prompt |
| 📝 一键生成 | 输出可直接使用的优化版简历 | Agent工作流编排 |

## 🎬 Demo效果

**输入：**
- 原始简历：一段平铺直叙的实习经历
- 目标JD：字节跳动 AI产品经理实习生

**输出：**
```
【诊断报告】
✗ 缺乏量化数据（0/3条经历有数字）
✗ 未体现AI相关技能（JD要求"熟悉LLM应用"）
✗ 动词使用单调（"负责"出现5次）

【优化建议】
原文：负责公司公众号运营
改写：独立运营公司公众号3个月，通过A/B测试选题策略，
     粉丝从500增长至2300（+360%），单篇最高阅读量1.2万
```

完整示例见 [`examples/`](./examples/) 目录。

## 🏗️ 项目架构

```
用户输入(简历 + JD)
       ↓
  ┌────────────┐
  │ Agent调度器 │
  └────────────┘
       ↓
  ┌────────────────────────────────┐
  │  ① 简历解析模块（结构化抽取）    │
  │  ② JD关键词模块（要求项提取）    │
  │  ③ 诊断模块（4维评分）          │
  │  ④ 优化模块（STAR改写）         │
  └────────────────────────────────┘
       ↓
   结构化优化报告
```

## 🛠️ 技术栈

- **LLM**: Claude 3.5 Sonnet / GPT-4o（可切换）
- **Prompt工程**: Chain-of-Thought + Few-shot + 结构化输出
- **后端**: Python 3.9+
- **核心库**: anthropic / openai, pydantic

## 🚀 快速开始

```bash
# 1. 克隆项目
git clone https://github.com/yourname/ai-resume-optimizer.git
cd ai-resume-optimizer

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置API Key（在.env文件中）
cp .env.example .env
# 编辑.env，填入你的ANTHROPIC_API_KEY

# 4. 运行
python src/main.py --resume examples/before.txt --jd examples/jd.txt
```

## 📂 项目文档

本项目不仅是代码实现，更包含完整的**产品思考过程**，这是我作为AI产品方向求职者的核心交付物：

- 📋 [产品需求文档 PRD](./docs/PRD.md) - 完整的产品设计思路
- 🔍 [用户调研报告](./docs/用户调研报告.md) - 20份问卷+5个深访
- 🧠 [Prompt工程文档](./docs/Prompt工程文档.md) - Prompt迭代全过程
- 📈 [数据复盘报告](./docs/数据复盘报告.md) - 上线后真实数据
- 🆚 [竞品分析](./docs/竞品分析.md) - vs 超级简历/5星简历/ChatGPT

## 📊 真实数据（小范围测试）

在30位同学的真实测试中：
- 87%认为优化后简历"明显更好"
- 平均简历评分从 5.2 → 7.8（10分制）
- 4位同学使用优化版简历后获得面试邀约

## 💡 我从这个项目学到了什么

作为AI产品方向求职者，这个项目让我对以下问题有了一手认知：

1. **LLM不是万能的**：Prompt写不好，输出就是"正确的废话"。我迭代了17版Prompt才得到稳定输出。
2. **结构化输出是Agent落地的关键**：直接让LLM"给建议"会发散，要用JSON Schema约束。
3. **用户真正要的不是"功能"而是"结果"**：用户不关心你用了什么模型，只关心"我的简历变好了吗"。
4. **AI产品的护城河在Prompt+数据飞轮**：模型大家都能调，但行业Know-how沉淀在Prompt里。

## 🔮 后续规划

- [ ] 接入更多LLM（Kimi、豆包）做对比测试
- [ ] 开发Web界面（Streamlit）
- [ ] 增加"模拟面试官"功能
- [ ] 沉淀100份不同行业简历，做RAG优化

## 📮 联系我

如果你也在做AI产品，或者对这个项目有反馈，欢迎交流：

- 📧 Email: xxinyu173@gmail.com

---

> 这是我在求职AI产品/运营方向过程中独立完成的项目，从用户调研、PRD撰写、Prompt设计到代码实现、数据复盘全部由我一人完成。希望它能成为我们交流的起点。
