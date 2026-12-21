# Pika Skills

个人 Codex Skill 仓库。独立技能放在根目录，技能套件保留上游目录结构。

## Skill 索引

| Skill | 说明 | 入口 |
| --- | --- | --- |
| `pstack` | 包含 `how`、`why`、`poteto-mode` 等 59 个技能，涵盖代码理解、方案设计、开发和验证。 | [使用指南](./pstack/skills/poteto-help/SKILL.md) · [技能目录](./pstack/skills/) |
| `code-format` | 按项目规范检查和格式化 Java 与 MyBatis Mapper XML，支持 CloudCanal canal-format 检查。 | [`SKILL.md`](./code-format/SKILL.md) |
| `social-card-skill` | 小红书图文、杂志风与瑞士风卡片、公众号封面。 | [`SKILL.md`](./social-card-skill/SKILL.md) |
| `yalei-wechat` | 为「亚雷时光机」排版公众号文章、拟标题和摘要、设计手绘封面，并核对图片左上角署名的等距留白。 | [`SKILL.md`](./yalei-wechat/SKILL.md) |
| `pika-idea-control` | 通过 Pika Control 插件管理 IDEA Run/Debug 服务与 Changelist。 | [`SKILL.md`](./pika-idea-control/SKILL.md) |
| `notify-feishu-completion` | 工作完成后发送飞书通知。 | [`SKILL.md`](./notify-feishu-completion/SKILL.md) |
| `border-markdown-images` | 给文档 PNG 截图加上 1px 黑边、白边距和阴影。 | [`SKILL.md`](./border-markdown-images/SKILL.md) |

## pstack 来源

`pstack/` 保留了 [cursor/plugins 的 398a438 版本](https://github.com/cursor/plugins/tree/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack)和 [MIT 许可证](./pstack/LICENSE)。在 Codex 中安装时，选择 `pstack/skills/` 下的技能子目录。部分工作流依赖 Cursor 专有功能。

## 目录

```text
pika-skills/
├── pstack/
│   ├── skills/
│   ├── docs/
│   └── README.md
├── code-format/
├── social-card-skill/
├── yalei-wechat/
├── pika-idea-control/
│   ├── SKILL.md
│   ├── agents/
│   ├── references/
│   ├── scripts/
│   ├── tests/
│   └── idea-plugin/          # Pika Control IntelliJ IDEA 插件工程
├── border-markdown-images/
└── notify-feishu-completion/
```
