# Pika Skills

个人 Codex Skill 仓库。每个 Skill 都是根目录下的独立目录。

## Skill 索引

| Skill | 说明 | 入口 |
| --- | --- | --- |
| `code-format` | 按项目规范检查和格式化 Java 与 MyBatis Mapper XML，支持 CloudCanal canal-format 检查。 | [`SKILL.md`](./code-format/SKILL.md) |
| `gh-update-branch-pr` | 根据当前分支的真实变更更新已有 GitHub PR。 | [`SKILL.md`](./gh-update-branch-pr/SKILL.md) |
| `social-card-skill` | 小红书图文、杂志风与瑞士风卡片、公众号封面。 | [`SKILL.md`](./social-card-skill/SKILL.md) |
| `xhs-cover` | 浅色宋体小红书封面，支持双细线与双引号风格、三种配色，替换文字即可导出 HTML 和 PNG。 | [`SKILL.md`](./xhs-cover/SKILL.md) |
| `yalei-image-signature` | 在图片左上角添加日期和「亚雷时光机」账号署名，核对裁切后的左边距与上边距是否相等。 | [`SKILL.md`](./yalei-image-signature/SKILL.md) |
| `pika-idea-control` | 通过 Pika Control 插件管理 IDEA Run/Debug 服务与 Changelist。 | [`SKILL.md`](./pika-idea-control/SKILL.md) |
| `notify-feishu-completion` | 工作完成后发送飞书通知。 | [`SKILL.md`](./notify-feishu-completion/SKILL.md) |
| `edge-tts-voiceover` | 使用 Edge 在线自然音色生成中文配音、男女声试听、MP3 和同步字幕。 | [`SKILL.md`](./edge-tts-voiceover/SKILL.md) |
| `border-markdown-images` | 给文档 PNG 截图加上 1px 黑边、白边距和阴影。 | [`SKILL.md`](./border-markdown-images/SKILL.md) |

## 目录

```text
pika-skills/
├── code-format/
├── gh-update-branch-pr/
├── social-card-skill/
├── xhs-cover/
├── yalei-image-signature/
├── pika-idea-control/
│   ├── SKILL.md
│   ├── agents/
│   ├── references/
│   ├── scripts/
│   ├── tests/
│   └── idea-plugin/          # Pika Control IntelliJ IDEA 插件工程
├── edge-tts-voiceover/
├── border-markdown-images/
└── notify-feishu-completion/
```
