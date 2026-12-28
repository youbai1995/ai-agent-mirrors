#!/usr/bin/env python3
import hashlib
import json
import os


def fmt_mb(size: int) -> str:
    return f"{size / (1024 * 1024):.1f} MB"


def main() -> None:
    repo = os.environ["REPO"]
    tag = os.environ["TAG"]
    sync_date = os.environ["SYNC_DATE"]
    agy_desktop_ver = os.environ.get("AGY_DESKTOP_VER", "latest")
    agy_cli_ver = os.environ.get("AGY_CLI_VER", "latest")
    claude_mac_ver = os.environ.get("CLAUDE_MAC_VER", "latest")
    codex_ver = os.environ.get("CODEX_VER", "latest")

    dist_dir = "dist"
    assets = {}

    if os.path.isdir(dist_dir):
        for fname in sorted(os.listdir(dist_dir)):
            fpath = os.path.join(dist_dir, fname)
            if not os.path.isfile(fpath):
                continue
            size = os.path.getsize(fpath)
            if size < 1024 * 1024:
                continue
            h = hashlib.sha256()
            with open(fpath, "rb") as f:
                for chunk in iter(lambda: f.read(1024 * 1024), b""):
                    h.update(chunk)
            ver = "latest"
            if fname.startswith("Antigravity-"):
                ver = agy_desktop_ver
            elif fname.startswith("agy_cli_"):
                ver = agy_cli_ver
            elif fname == "Claude-Desktop-darwin-universal.dmg":
                ver = claude_mac_ver
            elif fname.startswith("Codex-"):
                ver = codex_ver
            assets[fname] = {
                "version": ver,
                "url": f"https://github.com/{repo}/releases/download/{tag}/{fname}",
                "sha256": h.hexdigest(),
                "size": size,
            }

    manifest = {
        "tag": tag,
        "updated_at": sync_date,
        "assets": assets,
    }
    with open("manifest.json", "w", encoding="utf-8") as out:
        json.dump(manifest, out, indent=2, ensure_ascii=False)
        out.write("\n")

    def row_for(label: str, fname: str) -> str:
        info = assets.get(fname)
        if not info:
            return f"| {label} | `{fname}` | - | - | 暂未同步 | - |\n"
        url = info["url"]
        fast1 = f"https://ghfast.top/{url}"
        fast2 = f"https://gh-proxy.com/{url}"
        sha_short = info["sha256"][:16] + "…"
        return (
            f"| {label} | `{fname}` | `{info['version']}` | {fmt_mb(info['size'])} "
            f"| [GitHub 原链]({url}) · [国内加速 1]({fast1}) · [国内加速 2]({fast2}) "
            f"| `{sha_short}` |\n"
        )

    lines = [
        "# AI Agent Mirrors (`ai-agent-mirrors`)\n\n",
        "> **Automated Official Installer Mirror for AI Coding Agents** — **Google Antigravity (Desktop & `agy` CLI)**, **Claude Desktop**, and **OpenAI Codex Desktop**.\n",
        ">\n",
        "> 每 6 小时自动从官方源同步最新原版安装包（保留 Anthropic / Google / OpenAI 原始数字签名，零修改），提供 GitHub Release 直链与中国大陆加速下载链接。\n\n",
        f"[![Last Sync](https://img.shields.io/badge/Last_Sync-{sync_date.replace('-', '--')}-2563EB)](#)\n",
        f"[![Manifest CDN](https://img.shields.io/badge/Manifest-jsDelivr_CDN-0E7A8A)](https://fastly.jsdelivr.net/gh/{repo}@main/manifest.json)\n",
        "[![Companion App](https://img.shields.io/badge/Companion_App-WireLoom-D97757)](https://github.com/youbai1995/wireloom)\n\n",
        "---\n\n",
        "## 💡 推荐搭配：[WireLoom](https://github.com/youbai1995/wireloom) 一站式 AI 编码工具工作台\n\n",
        "如果你希望**免命令行一键安装/更新**上述所有 CLI 与桌面应用，并在图形界面中**统一配置切换第三方 API（支持跨协议转换）、同步 MCP Servers 与 Skills、管理跨工具会话历史**，欢迎使用本镜像源的官方配套桌面工具 **[WireLoom](https://github.com/youbai1995/wireloom)**（已原生内置本镜像源与数字签名校验）。\n\n",
        "---\n\n",
        f"## 📦 最新安装包下载列表（自动更新于 `{sync_date}`）\n\n",
        f"### 1. Google Antigravity 桌面版 (`{agy_desktop_ver}`)\n",
        "| 平台 / 架构 | 文件名 | 版本 | 大小 | 下载链接（含大陆加速） | SHA-256 (前 16 位) |\n",
        "| :--- | :--- | :--- | :--- | :--- | :--- |\n",
        row_for("Windows x64", "Antigravity-x64.exe"),
        row_for("Windows ARM64", "Antigravity-arm64.exe"),
        row_for("macOS Apple Silicon (M 系列)", "Antigravity-darwin-arm64.dmg"),
        row_for("macOS Intel (x64)", "Antigravity-darwin-x64.dmg"),
        "\n",
        f"### 2. Google Antigravity CLI (`agy` `{agy_cli_ver}`)\n",
        "| 平台 / 架构 | 文件名 | 版本 | 大小 | 下载链接（含大陆加速） | SHA-256 (前 16 位) |\n",
        "| :--- | :--- | :--- | :--- | :--- | :--- |\n",
        row_for("Windows x64", "agy_cli_windows_x64.zip"),
        row_for("Windows ARM64", "agy_cli_windows_arm64.zip"),
        row_for("macOS Apple Silicon (arm64)", "agy_cli_mac_arm64.tar.gz"),
        row_for("macOS Intel (x64)", "agy_cli_mac_x64.tar.gz"),
        row_for("Linux x64 (glibc)", "agy_cli_linux_x64.tar.gz"),
        row_for("Linux ARM64 (glibc)", "agy_cli_linux_arm64.tar.gz"),
        "\n",
        "### 3. Claude Desktop 官方桌面版\n",
        "| 平台 / 架构 | 文件名 | 版本 | 大小 | 下载链接（含大陆加速） | SHA-256 (前 16 位) |\n",
        "| :--- | :--- | :--- | :--- | :--- | :--- |\n",
        row_for("Windows x64 (MSIX)", "Claude-Desktop-win32-x64.msix"),
        row_for("macOS Universal (DMG)", "Claude-Desktop-darwin-universal.dmg"),
        "\n",
        f"### 4. OpenAI Codex Desktop 桌面版 (`{codex_ver}`)\n",
        "| 平台 / 架构 | 文件名 | 版本 | 大小 | 下载链接（含大陆加速） | SHA-256 (前 16 位) |\n",
        "| :--- | :--- | :--- | :--- | :--- | :--- |\n",
        row_for("Windows x64 (MSIX)", "Codex-Desktop-win32-x64.msix"),
        row_for("macOS (DMG)", "Codex-Desktop-darwin.dmg"),
        "\n---\n\n",
        "## 🔍 机器可读清单 (`manifest.json`)\n\n",
        "其它工具或脚本可直接通过以下 CDN 地址获取最新版本号、下载链接与完整 64 位 SHA-256 校验值：\n",
        f"- **jsDelivr CDN（国内推荐）**：`https://fastly.jsdelivr.net/gh/{repo}@main/manifest.json`\n",
        f"- **GitHub Raw**：`https://raw.githubusercontent.com/{repo}/main/manifest.json`\n\n",
        "## 🔒 安全声明\n\n",
        "本仓库完全由 [GitHub Actions](.github/workflows/sync.yml) 自动化脚本从 Google、Anthropic、OpenAI 官方分发端点拉取并原样上传，不做任何解包或重打包。所有安装包均保留原厂商数字签名（Windows Authenticode / macOS Developer ID），完整 SHA-256 详见 [`manifest.json`](manifest.json)。\n",
    ]

    with open("README.md", "w", encoding="utf-8") as out:
        out.writelines(lines)


if __name__ == "__main__":
    main()
