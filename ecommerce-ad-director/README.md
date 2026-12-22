# ecommerce-ad-director

**商业级电商投流编导与平台无关视觉大纲 Skill**

将任意产品实拍图、口头卖点简述、竞品对标视频或已有草稿，转化为可直接审定并下发制作的千川/抖音投流编导方案：
- **产品视觉锁定基因**：先看图锁死器型、材质、纹饰与防跑偏锚点。
- **模块化换头脚本**：1 套通用高信任卖货母片 + 3 套来自不同流派的原创高反差戏剧开头（内置 8 大防套壳风格池）。
- **成熟编导写法**：保留人物心理状态、情绪潜台词与微表情留白；15 字内口语短句去 AI 腔。
- **平台无关通用视觉提示词大纲**：不绑定任何单一视频生成软件语法，方便客户先审核编导效果，达标后再自由导入下游任意视频工具或实拍团队执行。
- **千川广审合规防火墙**：自动拦截并合规转译绝对化用语、功效承诺、民俗玄学词与虚假背书。

## 目录结构

```text
ecommerce-ad-director/
├── SKILL.md                                  # 核心编导指令与工作流入口
├── README.md                                 # 跨平台安装与开发调用说明
└── references/
    ├── style-matrix.md                       # 8大防套壳原创风格池（可持续追加）
    ├── script-and-visual-templates.md        # 编导脚本与通用视觉大纲标准模板
    └── compliance-firewall.md                # 千川/抖音广审合规避坑改写表
```

## 跨平台安装与调用方式

### 1. Claude Code / OpenClaw / 支持 Agent Skills 标准的框架
将整个 `ecommerce-ad-director/` 文件夹放入项目的 `skills/` 目录（或全局 `~/.claude/skills/` 目录），重启或刷新即可自动识别触发。

### 2. Gemini / 支持上传 Skill 的对话平台
直接导入 `ecommerce-ad-director-skill.zip` 或上传 `SKILL.md` 及 `references/` 目录即可启用。

### 3. 自建商业 SaaS 网站 / Coze / Dify / API 开发者调阅
- 将 `SKILL.md` 正文作为主 Agent 的 System Prompt。
- 将 `references/` 下的 3 个 Markdown 文件挂载为知识库或按步骤动态注入上下文。
- 业务流建议采用**两段式解耦**：
  1. 本 Skill 输出「完整编导脚本 + 平台无关通用视觉大纲」供付费客户审核确认；
  2. 客户点击确认后，再由下游独立的“视频平台适配器”将通用视觉大纲转译为对应视频模型 API 参数并生成视频。

## 持续迭代方法
- 每当跑出新的爆量开头流派，只需按固定格式追加到 `references/style-matrix.md` 末尾。
- 每当遇到新的平台审核驳回规则，只需追加到 `references/compliance-firewall.md`，全站即刻生效。
