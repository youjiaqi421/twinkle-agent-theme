# dsh-twinkle-theme

把 [twinkle-agent-theme](https://github.com/youjiaqi421/twinkle-agent-theme) v3 的 15 套星星人配色与壁纸适配到 DeepSeek Harness（DSH）Web 客户端的本地主题插件。

## 用法

安装后在 DSH Web 的 **设置 → 通用设置 → 星星人主题** 里，从下拉框选择：

- **基础主题**：星星人 · Twinkle Star、小宝请发财 · Xiaobao Rich
- **系列手办（一代～七代）**：我们都是星星人、来自星星的礼物、123星星人、点亮时刻、美味时刻、怦然星动、好好生活
- **单款手办**：小蜜蜂爱语、小恶魔星、种下心愿、The Moment
- **相关**：星星农场、星星邮局
- **DSH 默认外观（关闭主题）**：恢复 DSH 自带外观

明暗跟随「设置 → 通用设置 → 外观」里的浅色 / 深色 / 跟随系统。选择主题后，行内的「壁纸」开关可以单独关闭背景插画；主题选择与壁纸开关立即生效，并保存在当前浏览器。选择「DSH 默认外观」时壁纸开关会隐藏，恢复主题后重新出现。

## 适配方式

- 从原主题仓库 `themes/*.json` 的 `seeds` 生成 155 个 `--dsw-*` 主题 token 的浅色 / 深色值，通过公开的 `ctx.theme.overrideTokens()` 叠加在 DSH 当前明暗主题之上。切换浅色 / 深色不需要刷新。
- 使用 `conversation.hero.frame` 槽位在会话内容下方画壁纸，不修改 DSH 的 DOM 或样式类；壁纸不透明度使用原主题的 home / chat 两档值。
- 主题选择注册在 `settings.general.item` 槽位，与 DSH 自带「外观」「字号大小」同一设置分组。
- 侧边栏加了主题柔光渐变；选中的会话使用侧边栏强调色和 2px 主色左条，悬停使用品牌色浅染。默认外观下这些细节会随主题一起关闭。
- 原主题的 `syntax` 调色板映射到 Shiki 的 `--shiki-token-*` 变量；其余主题没有 syntax 数据时使用 seeds 推导，并调整到代码块背景上的对比度不低于 4.5:1。
- 不增加模型请求，也不读取会话内容；停用或卸载插件会撤回 token 覆盖、样式与壁纸。

## 文件

| 文件 | 用途 |
|---|---|
| `client.js` | Web 客户端插件：token 覆盖、设置行、壁纸层、本地持久化 |
| `index.js` | Host 侧的占位入口 |
| `cordis.patch.yml` | Bundle 行：`twinkle-theme` |
| `locale/zh.json`、`locale/en.json` | 插件管理器里的标题与说明 |
| `icon.svg` | 插件图标（来自原主题仓库） |
| `assets/*.jpg` | 15 张原画壁纸（来自原主题仓库） |
| `LICENSE` | 原主题仓库的 MIT 许可 |

## 已知限制

- 适配的是 DSH 0.3.0-rc.4 的 `--dsw-*` token 和公开槽位；DSH 大版本升级后 token 或槽位变化时可能需要重新核对。
- 主题选择保存在当前浏览器的 localStorage，不跨设备同步；浏览器清理站点数据后回到默认的 Twinkle Star 主题。
- 未改动 DSH 的设置 schema；浅色 / 深色仍由 DSH 自带的「外观」行控制。
- 原主题包的 15 套主题都在这里；原仓库的 Codex、VS Code、终端适配不在此插件范围内。

## 许可与来源

- 配色种子、壁纸与图标来自 [twinkle-agent-theme](https://github.com/youjiaqi421/twinkle-agent-theme)，沿用原仓库的 MIT 许可与素材说明；壁纸的再分发请遵循原仓库的版权提示。
- 本目录新增的是 DSH 适配代码（token 映射、设置行、壁纸层）。
