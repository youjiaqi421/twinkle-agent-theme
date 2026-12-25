#!/usr/bin/env node
/**
 * Zero-intrusion WorkBuddy Theme Injector (via local CDP, no app.asar modification).
 * Uses Node.js built-in fetch + WebSocket (Node 22+, zero npm dependencies).
 *
 * Usage:
 *   node tools/workbuddy-theme.mjs                       # Apply princess-rich-light (小宝请发财)
 *   node tools/workbuddy-theme.mjs s04-light-up-dark     # Apply any theme ID from themes/*.json
 *   node tools/workbuddy-theme.mjs --list                # List all 30 available theme IDs
 *   node tools/workbuddy-theme.mjs --reset               # Remove injected theme CSS
 *   node tools/workbuddy-theme.mjs s01-we-are-stars-light --opacity 0.45
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, "..");
const THEMES_DIR = path.join(REPO_ROOT, "themes");
const CDP_PORT = Number(process.env.WORKBUDDY_CDP_PORT || 9229);

function listThemes() {
  return fs
    .readdirSync(THEMES_DIR)
    .filter((f) => f.endsWith(".json"))
    .sort()
    .map((f) => {
      const data = JSON.parse(fs.readFileSync(path.join(THEMES_DIR, f), "utf8"));
      return { id: data.id || f.replace(/\.json$/, ""), label: data.label, mode: data.mode, file: f };
    });
}

function buildThemeCss(theme, customOpacity) {
  const s = theme.seeds || {};
  const isDark = theme.mode === "dark";
  const bg = s.background || (isDark ? "#241724" : "#FCE8EF");
  const fg = s.foreground || (isDark ? "#FFF2F7" : "#3A1F2B");
  const sidebar = s.sidebar || (isDark ? "#1B101C" : "#F7D1DF");
  const card = s.card || (isDark ? "#352335EB" : "#FFF7FAEB");
  const primary = s.primary || (isDark ? "#FBD872" : "#C44278");
  const link = s.link || primary;
  const border = s.border || (isDark ? "rgba(255,255,255,0.14)" : "rgba(180,110,140,0.28)");

  const wp = theme.wallpapers?.chat || theme.wallpapers?.home;
  let wpDataUri = "";
  let wpOpacity = customOpacity ?? (wp?.opacity ?? (isDark ? 0.30 : 0.42));
  if (wp?.src) {
    const absWp = path.join(REPO_ROOT, wp.src);
    if (fs.existsSync(absWp)) {
      const ext = path.extname(absWp).toLowerCase();
      const mime = ext === ".png" ? "image/png" : ext === ".webp" ? "image/webp" : "image/jpeg";
      wpDataUri = `data:${mime};base64,${fs.readFileSync(absWp).toString("base64")}`;
    }
  }

  const cardBg = isDark ? "rgba(38, 26, 42, 0.84)" : "rgba(255, 250, 252, 0.86)";
  const inputBg = isDark ? "rgba(44, 30, 48, 0.92)" : "rgba(255, 252, 253, 0.92)";
  const sidebarGlass = isDark ? `${sidebar}E6` : `${sidebar}D9`;

  return `
:root,
html.light,
html.dark,
html.cb-light,
html.cb-dark {
  --sk-bg: ${bg} !important;
  --sk-titlebar-bg: ${sidebar} !important;
  --sk-sidebar-bg: ${sidebar} !important;
  --sk-content-bg: transparent !important;
  --sk-statusbar-bg: ${sidebar} !important;
  --sk-border-color: ${border} !important;
  --window-background: ${bg} !important;
  --conversation-shell-bg: transparent !important;
  --conversation-shell-fg: ${fg} !important;
  --cb-vscode-editor-background: transparent !important;
  --cb-vscode-sideBar-background: ${sidebar} !important;
  --cb-vscode-input-background: ${inputBg} !important;
  --cb-vscode-dropdown-background: ${inputBg} !important;
  --cb-vscode-titleBar-activeBackground: ${sidebar} !important;
  --cb-vscode-titleBar-inactiveBackground: ${sidebar} !important;
  --cb-vscode-widget-border: ${border} !important;
  --cb-vscode-panel-border: ${border} !important;
  --cb-vscode-button-background: ${primary} !important;
  --cb-vscode-button-hoverBackground: ${primary} !important;
  --cb-vscode-textLink-foreground: ${link} !important;
  --cb-panel-bg-primary: ${cardBg} !important;
  --cb-text-primary: ${fg} !important;
  --cb-text-link: ${link} !important;
  --cb-bg-secondary: ${sidebar} !important;
  --cb-team-member-card-background: ${cardBg} !important;
}

html,
body {
  background-color: ${bg} !important;
  color: ${fg} !important;
}

.teams-container,
.teams-grid-scroll-content,
.layout-window-frame__body,
.conversation-shell,
.conversation-shell__header,
.conversation-shell__body,
.conversation-shell__footer,
.conversation-messages,
main.wb-home-route,
main {
  background-color: transparent !important;
  color: ${fg} !important;
}

.layout-window-frame__body {
  position: relative !important;
  min-height: 100vh !important;
}

${
  wpDataUri
    ? `
body::before {
  content: "";
  position: fixed;
  inset: 0;
  z-index: 0;
  pointer-events: none;
  background-color: ${bg};
  background-image: url("${wpDataUri}");
  background-size: cover;
  background-position: center center;
  background-repeat: no-repeat;
  opacity: ${wpOpacity};
}

#root {
  position: relative;
  z-index: 1;
}
`
    : ""
}

.layout-window-frame__nav,
.conversation-list {
  background-color: ${sidebarGlass} !important;
  border-right: 1px solid ${border} !important;
  backdrop-filter: blur(12px);
  color: ${fg} !important;
}

.layout-window-frame__nav *,
.conversation-list * {
  color: inherit;
}

.wb-home-composer,
.wb-home-composer__input-slot,
.wb-home-composer__below-input,
.wb-home-route__input-wrap,
.wb-home-route__input {
  background-color: transparent !important;
  backdrop-filter: none !important;
}

.cr-input-box {
  background-color: ${inputBg} !important;
  border-color: ${border} !important;
  border-radius: 16px !important;
  overflow: hidden !important;
  backdrop-filter: blur(12px);
}

.cr-input-container {
  background-color: transparent !important;
  border-color: ${border} !important;
}

.wb-home-composer__below-input button,
.wb-home-composer__below-input a {
  background-color: ${cardBg} !important;
  border-color: ${border} !important;
  backdrop-filter: blur(8px);
}
`.trim();
}

async function evalOnAllPages(jsExpr) {
  const res = await fetch(`http://127.0.0.1:${CDP_PORT}/json/list`);
  const targets = await res.json();
  const pages = targets.filter((t) => t.type === "page" && t.webSocketDebuggerUrl);
  if (!pages.length) {
    throw new Error(`No WorkBuddy renderer page found on CDP port ${CDP_PORT}`);
  }
  for (const page of pages) {
    const ws = new WebSocket(page.webSocketDebuggerUrl);
    await new Promise((resolve, reject) => {
      ws.addEventListener("open", resolve);
      ws.addEventListener("error", reject);
    });
    await new Promise((resolve) => {
      const id = Math.floor(Math.random() * 1e6);
      const onMsg = (ev) => {
        const msg = JSON.parse(ev.data);
        if (msg.id === id) {
          ws.removeEventListener("message", onMsg);
          resolve(msg);
        }
      };
      ws.addEventListener("message", onMsg);
      ws.send(JSON.stringify({ id, method: "Runtime.evaluate", params: { expression: jsExpr, returnByValue: true } }));
    });
    ws.close();
  }
  return pages.length;
}

async function main() {
  const args = process.argv.slice(2);
  if (args.includes("--list")) {
    for (const t of listThemes()) {
      console.log(`  ${t.id.padEnd(32)} ${t.label} (${t.mode})`);
    }
    return;
  }

  if (args.includes("--reset")) {
    const count = await evalOnAllPages(`(() => { const el = document.getElementById("twinkle-workbuddy-theme"); if (el) el.remove(); return "reset"; })()`);
    console.log(`✅ Removed Twinkle Star theme from ${count} WorkBuddy window(s).`);
    return;
  }

  let themeId = "princess-rich-light";
  let opacity = undefined;
  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--opacity" && args[i + 1]) {
      opacity = Number(args[++i]);
    } else if (!args[i].startsWith("--")) {
      themeId = args[i];
    }
  }

  const themePath = path.join(THEMES_DIR, `${themeId}.json`);
  if (!fs.existsSync(themePath)) {
    console.error(`Theme not found: ${themeId}. Run with --list to see all 30 themes.`);
    process.exit(1);
  }

  const theme = JSON.parse(fs.readFileSync(themePath, "utf8"));
  const css = buildThemeCss(theme, opacity);
  const injectExpr = `(() => {
    let el = document.getElementById("twinkle-workbuddy-theme");
    if (!el) {
      el = document.createElement("style");
      el.id = "twinkle-workbuddy-theme";
      document.head.appendChild(el);
    }
    el.textContent = ${JSON.stringify(css)};
    return "applied";
  })()`;

  const count = await evalOnAllPages(injectExpr);
  console.log(`✨ Applied 「${theme.label} (${theme.mode})」 to ${count} WorkBuddy window(s)!`);
}

main().catch((err) => {
  console.error("❌ WorkBuddy theme injection failed:", err.message);
  process.exit(1);
});
