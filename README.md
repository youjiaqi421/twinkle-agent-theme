# ✨ 星星人 · Twinkle Star — 全平台 AI Agent 主题包

> 一套把 **Vibe Coding** 变可爱的全平台主题包，包含 **星星人 · Twinkle Star** 与 **小宝请发财 · Xiaobao Rich** 双主题（浅色 / 深色双模式 + 原画壁纸 + 一键自定义横幅文字），同时适配 **Antigravity · WorkBuddy · Codex（App & CLI）· Claude Code 终端 · VS Code / IDE · ZCode · DeepSeek Harness（DSH）**。

---

## 🎨 主题一览

| 主题 | 模式 | 配色风格 & 特色 |
| :--- | :---: | :--- |
| **⭐ 星星人 · Twinkle Star** | Light / Dark | 暖蜜桃奶油底 + 草莓牛奶粉侧边栏 + 树莓樱桃红主色（深色：莓果可可夜空 + 星星奶黄） |
| **👑 小宝请发财 · Xiaobao Rich** | Light / Dark | 樱花牛奶粉底 + 轻磨砂半透明卡片 + 马卡龙五彩语法高亮 + 高清晰度「小宝请发财」壁纸（支持自定义任意文字） |
| **🎨 一代 · 我们都是星星人** | Light / Dark | 原创水彩绘本手绘 · 四只马卡龙星星人提灯合照（暖香草奶油底 + 樱花粉云彩） |
| **🎁 二代 · 来自星星的礼物** | Light / Dark | 原创水彩绘本手绘 · 冬日三只星星人包扎星光礼盒（暖象牙奶油底 + 莓果丝带红） |
| **🎈 三代 · 123星星人** | Light / Dark | 原创水彩绘本手绘 · 星星气球与泡泡派对（阳光奶黄底 + 天空蓝云朵） |
| **🏮 四代 · 点亮时刻** | Light / Dark | 原创水彩绘本手绘 · 暮紫星空下点亮萤火虫星光罐（深色模式绝配！） |
| **🧁 五代 · 美味时刻** | Light / Dark | 原创水彩绘本手绘 · 纸杯蛋糕、可颂、草莓奶昔与蜂蜜松饼烘焙屋 |
| **💗 六代 · 怦然星动** | Light / Dark | 原创水彩绘本手绘 · 樱花瓣与爱心气球双星人（梦幻樱花粉底） |
| **🌿 七代 · 好好生活** | Light / Dark | 原创水彩绘本手绘 · 浇花、看书、喝热茶治愈日常（清新鼠尾草绿底） |
| **🐝 单款 · 小蜜蜂爱语** | Light / Dark | 原创水彩绘本手绘 · 抱蜂蜜罐的小蜜蜂星星人单图（暖蜂蜜奶黄底） |
| **😈 单款 · 小恶魔星** | Light / Dark | 原创水彩绘本手绘 · 抱弯月的小恶魔星星人单图（魅紫莓果夜空 · 深色绝配！） |
| **🌱 单款 · 种下心愿** | Light / Dark | 原创水彩绘本手绘 · 浇灌星光嫩芽的薄荷绿星星人单图（清新薄荷奶油底） |
| **🌠 单款 · The Moment** | Light / Dark | 原创水彩绘本手绘 · 坐云朵追流星的闪耀瞬间（午夜蓝星空 · 深色绝配！） |
| **🌾 相关 · 星星农场** | Light / Dark | 原创水彩绘本手绘 · 背带裤草帽摘草莓抱小羊的田园农场（阳光草地奶油底） |
| **📮 相关 · 星星邮局** | Light / Dark | 原创水彩绘本手绘 · 戴邮差帽寄星光信件、放纸飞机与白鸽邮包（晴空奶蓝底） |

---

## 📂 本地相册全自动变主题（放进你的图片，自动取色！）

把你本地收集的任意图片（`.jpg` / `.png` / `.webp`）放进 `my-wallpapers/` 目录（已加入 `.gitignore`，不会误推送到公开仓库），运行一行命令：

```bash
python3 ~/.gemini/config/plugins/twinkle-star-theme/tools/import-wallpapers.py
```

脚本会自动分析每张图片的主色与明暗度，生成符合 WCAG AA 对比度的 **Antigravity 主题 JSON** 与 **Codex Desktop App 导入串**，开箱即用！

---

## 🚀 一键安装（推荐）

### 方式一：终端一行命令全自动安装（Antigravity + Codex CLI + 终端）

```bash
# 安装 Antigravity 插件 + Codex CLI + 自动识别 Ghostty / Warp
curl -fsSL https://raw.githubusercontent.com/youjiaqi421/twinkle-agent-theme/main/install.sh | bash
```

**macOS 用户想顺便一键换上「小宝请发财」自带终端皮肤（含 1:1 清晰壁纸）：**

```bash
curl -fsSL https://raw.githubusercontent.com/youjiaqi421/twinkle-agent-theme/main/install.sh | bash -s -- --terminal xiaobao-light
```
（可选：`xiaobao-light` / `xiaobao-dark` / `star-light` / `star-dark`）

### 方式二：直接让 Antigravity Agent 帮你安装

在 Antigravity 对话框直接发送：

```text
帮我安装这个 Antigravity 主题插件：https://github.com/youjiaqi421/twinkle-agent-theme
```

### 方式三：手动克隆（Windows PowerShell / macOS / Linux）

- **macOS / Linux**：
  ```bash
  git clone https://github.com/youjiaqi421/twinkle-agent-theme.git ~/.gemini/config/plugins/twinkle-star-theme
  ```
- **Windows (PowerShell)**：
  ```powershell
  git clone https://github.com/youjiaqi421/twinkle-agent-theme.git "$env:USERPROFILE\.gemini\config\plugins\twinkle-star-theme"
  ```

安装后在 Antigravity **Settings → Appearance → Preset** 选择 **星星人 · Twinkle Star** 或 **小宝请发财 · Xiaobao Rich** 即可生效（内置终端自动同步配色）。

---

### 2. Codex Desktop App & Codex CLI

- **Codex Desktop App**：打开 **Settings → Appearance → Import**，复制 [`codex/codex-app-themes.txt`](./codex/codex-app-themes.txt) 中任意一行 `codex-theme-v1:{...}` 粘贴即生效。
- **Codex CLI**：
  ```bash
  mkdir -p ~/.codex/themes
  cp ~/.gemini/config/plugins/twinkle-star-theme/codex/cli/*.tmTheme ~/.codex/themes/
  ```
  在 Codex CLI 输入 `/theme` 选择对应主题即可。

---

### 3. Claude Code & 终端（macOS 终端 / iTerm2 / Ghostty / Warp）

已内置四大主流终端的全套 4 款配色：
- **macOS 自带终端（Terminal.app · 一键全自动含壁纸）**：
  ```bash
  bash ~/.gemini/config/plugins/twinkle-star-theme/tools/install-macos-terminal.sh xiaobao-light
  ```
  （支持 `xiaobao-light` / `xiaobao-dark` / `star-light` / `star-dark`，自动写入配色 + 专用壁纸 + 设为默认皮肤；完全退出终端 `Cmd + Q` 重开即生效！）
- **iTerm2**：导入 [`terminals/iterm2/*.itermcolors`](./terminals/iterm2/)（可在 **Window → Background Image** 挂 `assets/princess-rich.jpg` 或 `assets/star-man.jpg`）
- **Ghostty**：复制 [`terminals/ghostty/`](./terminals/ghostty/) 到 `~/.config/ghostty/themes/`
- **Warp**：复制 [`terminals/warp/*.yaml`](./terminals/warp/) 到 `~/.warp/themes/`

---

### 4. WorkBuddy（零入侵一键换肤，全 30 套主题通用）

不修改 `WorkBuddy.app` 任何文件、不破坏 macOS 签名，一行命令直接为 WorkBuddy 换上任意一套水彩星星人配色 + 壁纸：

```bash
# 默认应用「小宝请发财 · 浅色」
bash ~/.gemini/config/plugins/twinkle-star-theme/tools/launch-workbuddy-theme.sh

# 切换到任意一套（全部 15 套 / 30 个深浅模式通用，可 --list 查看）
bash ~/.gemini/config/plugins/twinkle-star-theme/tools/launch-workbuddy-theme.sh s04-light-up-dark
bash ~/.gemini/config/plugins/twinkle-star-theme/tools/launch-workbuddy-theme.sh s08-little-bee-light

# 一键恢复 WorkBuddy 原版外观
bash ~/.gemini/config/plugins/twinkle-star-theme/tools/launch-workbuddy-theme.sh --reset
```

---

### 5. VS Code / Antigravity IDE / Cursor & ZCode

- **VS Code / IDE（含集成终端）**：复制 [`vscode/settings-snippets.json`](./vscode/settings-snippets.json) 中对应主题的 `workbench.colorCustomizations` 到 `settings.json`。
- **ZCode**：[`zcode/twinkle-star.css`](./zcode/twinkle-star.css) 与 [`zcode/princess-rich.css`](./zcode/princess-rich.css) 提供完整深/浅 CSS 变量与壁纸规则。

---

### 6. DeepSeek Harness（DSH）

主题插件位于 [`dsh/`](./dsh/)，适配 DSH 0.3.0-rc.4，包含全部 15 套主题与壁纸。

1. 在 DSH Web 打开「插件 → 添加插件」，填入本仓库 `dsh/` 目录的本地路径安装。
2. 安装后在「设置 → 通用设置 → 星星人主题」的下拉框选择 Twinkle Star、小宝请发财、一代～七代、四款单款或相关主题。
3. 明暗跟随「外观」，行内「壁纸」开关可单独关闭壁纸；选择立即生效并保存在当前浏览器。

细节与限制见 [`dsh/README.md`](./dsh/README.md)。

---

## ✏️ 一键自定义横幅文字（小宝 / 宝宝 / 大宝 / 任意称呼）

本仓库内置纯净空白横幅底图 [`assets/princess-rich-blank.jpg`](./assets/princess-rich-blank.jpg) 与两种自定义工具：

- **网页可视化工具**：打开 [`tools/customize-banner.html`](./tools/customize-banner.html)，输入任意文字（内置 `小宝请发财` / `宝宝请发财` / `大宝请发财` / `公主请发财` 预设），一键导出替换 `assets/princess-rich.jpg`。
- **命令行一键生成**：
  ```bash
  python3 tools/customize-banner.py "大宝请发财"
  ```

---

## 🔄 更新与许可

```bash
cd ~/.gemini/config/plugins/twinkle-star-theme && git pull
```

- 代码与配色采用 [MIT License](./LICENSE) 开源；若需二次分发，请确保替换或使用的壁纸素材符合对应画师版权要求。
