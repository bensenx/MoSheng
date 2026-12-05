<p align="center">
  <img src="assets/icon.png" alt="MoSheng Logo" width="128" height="128">
</p>

<h1 align="center">墨声 MoSheng</h1>

<p align="center">
  <strong>Voice, into ink. — 声音，化为笔墨。</strong>
</p>

<p align="center">
  <a href="#中文">中文</a> ·
  <a href="#english">English</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/platform-Windows_|_macOS-blue" alt="Platform">
  <img src="https://img.shields.io/badge/python-3.12+-green" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-orange" alt="License">
  <img src="https://img.shields.io/badge/CUDA-12.8-76B900?logo=nvidia" alt="CUDA">
  <img src="https://img.shields.io/badge/Apple_Silicon-MPS-black?logo=apple" alt="MPS">
</p>

---

<a name="english"></a>

## What is MoSheng?

**MoSheng (墨声)** is a local voice input tool. Hold a hotkey, speak, release — your words are instantly transcribed and pasted into any application.

Powered by [Qwen3-ASR](https://huggingface.co/Qwen/Qwen3-ASR-1.7B). **Runs 100% offline.** No cloud, no data leaves your machine.

## Features

- 🎤 **Dual Hotkeys** — Push-to-talk / toggle mode with customizable keys
- ⚡ **Progressive Input** — auto-injects text on speech pauses, no need to wait until you finish
- ✂️ **Text Processing** — removes filler words (嗯/呃/um/uh…) and converts pauses to commas in progressive mode
- 🔒 **Speaker Verification** — SpeechBrain ECAPA-TDNN two-stage verification, responds only to your voice
- 🔄 **Multiple Models** — Qwen3-ASR-1.7B (accurate) / 0.6B (lightweight), switch in settings
- 📖 **Custom Vocabulary** — import CSV/TXT word lists to boost recognition of domain terms
- 🎨 **Live recording waveform** — needle-shaped strokes appear beside the inkblock microphone and travel to the right as you speak
- 🪟 **Native UI** — paper-colored settings and startup windows with an inkblock microphone logo
- 🌐 **Bilingual** — Chinese / English interface, auto-detected
- **Windows keyboard mode** — The Feibai caret icon shows a purple brush for Chinese and a purple pen nib for English within a Chinese IME. An English keyboard layout uses the same nib in a lighter teal. The ink adapts to the background. `中?` means the Chinese IME’s mode is unavailable. When an app provides no usable caret, the badge appears briefly in the focused window’s lower-right corner on focus or mode changes. Toggle it in **Settings → Preferences → Show input mode indicator**.
- 🚀 **Autostart** — one-click startup toggle
- 📦 **One-click Install** — download, run, done

## Platform Support

| | Windows | macOS |
|---|---|---|
| OS | Windows 10 / 11 | macOS 13+ (Apple Silicon) |
| GPU | NVIDIA CUDA 12.8 | Apple MPS (Metal) |
| Default Hotkey (PTT) | `CapsLock` | `Right ⌘` |
| Default Hotkey (Toggle) | `Right Ctrl` | `Fn + F5` |
| Autostart | Registry | launchd |
| UI Effect | DWM Acrylic | Native Qt |

## Requirements

### Windows

| Item | Requirement |
|------|-------------|
| GPU | NVIDIA GPU with CUDA 12.8 (RTX 30 series or above recommended) |
| VRAM | ~4 GB for 1.7B model / ~2 GB for 0.6B model |
| Disk | ~5 GB (model + dependencies) |

### macOS

| Item | Requirement |
|------|-------------|
| Chip | Apple Silicon (M1 / M2 / M3 / M4) |
| RAM | 16 GB recommended |
| Disk | ~5 GB (model + dependencies) |
| Permissions | Accessibility + Microphone |

> **⚠️ macOS users: Use the 1.7B model.** Our [benchmarks](results/benchmark.md) show 1.7B is 5-10× faster than 0.6B on Apple Silicon MPS.

## Installation

### Windows

#### Option A: Distribution Package (Recommended)

1. Download `MoSheng-vX.X.X-Windows.zip` from [Releases](https://github.com/bensenx/MoSheng/releases)
2. Extract to any directory
3. Run `MoSheng.exe`
4. The first launch prepares a per-user runtime under `%LOCALAPPDATA%\MoSheng\runtimes`. Later builds with the same CPU or CUDA dependencies reuse it, even when extracted to a different folder. On upgrade from an older release, MoSheng first tries the local wheel cache.
5. First launch downloads the ASR model (~3.4 GB)

#### Option B: From Source

```bash
git clone https://github.com/bensenx/MoSheng.git
cd MoSheng
uv run python main.py
```

### macOS

#### Option A: DMG Install (Recommended)

1. Download `MoSheng-vX.X.X-macOS.dmg` from [Releases](https://github.com/bensenx/MoSheng/releases)
2. Open the DMG and drag **MoSheng** to **Applications**
3. **First launch:** Right-click MoSheng.app → **Open** → click **Open** (Gatekeeper one-time prompt)
4. Grant **Accessibility** permission when prompted (System Settings → Privacy & Security → Accessibility)
5. Grant **Microphone** permission when prompted
6. First launch auto-installs Python dependencies via [uv](https://docs.astral.sh/uv/) (~3 min)
7. First launch downloads the ASR model (~3.4 GB)

> **Gatekeeper note:** MoSheng is not notarized with Apple. On first launch, macOS will show a security warning. Right-click → Open bypasses this. Alternatively, run in Terminal:
> ```bash
> xattr -cr /Applications/MoSheng.app
> ```

#### Option B: From Source

```bash
git clone https://github.com/bensenx/MoSheng.git
cd MoSheng
uv run python main.py
```

## Configuration

Right-click the system tray icon → **Settings** to open the settings window.

### Hotkeys

| Mode | Windows Default | macOS Default | Description |
|------|----------------|---------------|-------------|
| Push-to-talk (PTT) | `CapsLock` | `Right ⌘` | Hold to record, release to transcribe |
| Toggle | `Right Ctrl` | `Fn + F5` | Press to start, press again to stop |

Hotkeys are fully customizable. PTT mode has a 300 ms long-press threshold to prevent accidental triggers.

### Progressive Input

When enabled, text is automatically injected after a silence of 0.8 seconds — no need to wait until you finish speaking. Great for long paragraphs.

### Text Processing

Two optional post-processing steps applied after transcription:

- **Remove filler words** — strips common hesitation words: Chinese (嗯、呃、哦、那个、然后…) and English (um, uh, hmm, er…)
- **Smart punctuation** — in progressive mode, intermediate pauses become commas instead of periods; the final period is injected only at the end, producing flowing prose rather than choppy sentences

Both can be toggled independently in Settings → **Text Processing**.

### Speaker Verification

When enabled, only your registered voice is recognized. Go to Settings → **Enroll Voice** and record 3 audio segments.

> **Note:** Very short words (<1 second) may be incorrectly filtered when speaker verification is enabled, as there is insufficient audio for confident speaker identification.

### Custom Vocabulary

Add domain terms or names to `~/.mosheng/vocabulary.csv` (one per line) to improve recognition accuracy.

## Benchmark

Real-world voice test on **Apple M4 / 16GB / macOS 15.3.1**:

| Test | 1.7B | 0.6B |
|------|------|------|
| Simple Chinese | 1.06s ✅ | 3.43s ✅ |
| Daily conversation | 1.26s ✅ | 3.73s ✅ |
| Numbers & time | 1.76s ✅ | 17.35s ⚠️ |
| Mixed CN/EN | 1.58s ✅ | 16.40s ⚠️ |
| Technical terms | 1.78s ✅ | 19.58s ⚠️ |
| Long sentence | 3.64s ✅ | 32.50s 🐌 |
| English | 1.22s ✅ | 12.01s ⚠️ |
| Punctuation & tone | 1.20s ✅ | 9.45s ⚠️ |

**→ On Apple Silicon, 1.7B is 5-10× faster than 0.6B with identical accuracy.**

Full benchmark: [results/benchmark.md](results/benchmark.md)

## Tech Stack

| Layer | Technology | Notes |
|-------|-----------|-------|
| ASR | [Qwen3-ASR](https://huggingface.co/Qwen/Qwen3-ASR-1.7B) | 1.7B / 0.6B |
| Speaker Verification | [SpeechBrain ECAPA-TDNN](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) | 192-dim embeddings |
| UI | PySide6 (Qt 6) | Cross-platform |
| Audio Overlay | Qt Quick Canvas | Right-scrolling microphone levels |
| GPU | PyTorch (CUDA / MPS) | NVIDIA or Apple Silicon |
| Package Manager | [UV](https://docs.astral.sh/uv/) | Fast dependency resolution |

## Building

### Windows
```bash
uv run python scripts/build_dist.py
```

### macOS
```bash
uv run python scripts/build_macos.py
```

Produces `dist/MoSheng.app`. To create DMG:
```bash
hdiutil create -volname MoSheng -srcfolder dist/MoSheng.app -ov -format UDZO dist/MoSheng.dmg
```

## Changelog

### v1.4.3 · Windows

- Settings, the recording overlay and Windows system icons share the inkblock microphone identity. The recording meter scrolls to the right, and the Feibai caret icon distinguishes three input modes.
- Minimize the startup window to the taskbar while the model loads. Loading finishes in the background.

### v1.4.2 · Windows

- If a recording of up to two seconds produces the entire custom vocabulary, MoSheng retries once without hints before inserting text. Individual terms still use vocabulary hints.

### v1.4.1 · Windows

- At Windows sign-in, MoSheng starts in the tray. Opening MoSheng manually still shows loading progress.

### v1.4.0 · Windows

- Right-click the tray icon to pause dictation and free GPU memory. The Chinese/English caret indicator stays active. Choose **Resume dictation** after your game.
- Double-click the microphone tray icon to open the bilingual settings window.
- Compatible builds reuse the per-user Python runtime. Progressive recording uses fewer audio-buffer copies.

### v1.3.0

- **Silero VAD** — replaced RMS-based silence detection with [Silero VAD](https://github.com/snakers4/silero-vad) neural network for progressive input. No more per-mic threshold tuning; keyboard noise no longer triggers false positives.
- **Short sentence period suppression** — single words or short corrections (≤4 meaningful chars) no longer get a trailing period forced on them.
- **Simplified settings** — removed the silence threshold spinner (VAD handles it automatically). Only silence duration remains configurable.

### v1.2.0

- **Dual hotkey mode** — push-to-talk and toggle bindings can coexist, each independently configurable.
- **Progressive input** — auto-inject transcribed text on speech pauses without waiting until you finish.
- **Text processing** — filler word removal (嗯/呃/um/uh…) and smart punctuation (commas between clauses, period at end).
- **Hook auto-reinstall** — periodic reinstall of keyboard hook to prevent Windows from silently removing it.

## Project Structure

```
main.py                  Entry point
config.py                Default configuration
i18n.py                  Internationalization (zh/en)
settings_manager.py      Settings persistence
core/
  asr_qwen.py            Qwen3-ASR engine
  audio_recorder.py      Audio recording (sounddevice)
  vad.py                 Silero VAD wrapper (voice activity detection)
  speaker_verifier.py    Speaker verification (SpeechBrain)
  text_injector.py       Text injection (Ctrl+V / Cmd+V)
  hotkey_manager.py      Hotkey management (Win32 / CGEventTap)
  key_suppression_hook.py  Key suppression (Windows only)
  model_downloader.py    Model download manager
ui/
  app.py                 App coordinator (tray + worker)
  overlay_window.py      Audio overlay (Qt Quick)
  overlay.qml            QML scene
  settings_window.py     Settings window
  splash_screen.py       Splash screen
  styles.py              Theme styles
  enrollment_dialog.py   Voice enrollment dialog
utils/
  autostart.py           Autostart (Registry / launchd)
  logger.py              Logging config
scripts/
  build_dist.py          Windows distribution build
  build_macos.py         macOS .app + DMG build
  benchmark_models.py    Model benchmark script
assets/
  shaders/smoke.frag     GLSL fragment shader
results/
  benchmark.md           Performance benchmark report
```

---

<a name="中文"></a>

## 简介

**墨声 (MoSheng)** 是一款本地智能语音输入工具，支持 Windows 和 macOS。

按住快捷键说话 → 松手 → 文字自动粘贴到任意应用。

基于 [Qwen3-ASR](https://huggingface.co/Qwen/Qwen3-ASR-1.7B)，**100% 本地运行**，无需网络，隐私安全。

## 功能亮点

- 🎤 **双快捷键** — 按住录音 (PTT) / 按键切换，可自定义
- ⚡ **渐进式输入** — 说话停顿时自动注入已识别文本，无需等待说完
- 🔒 **声纹识别** — SpeechBrain ECAPA-TDNN 两级验证，只响应注册用户
- 🔄 **多模型选择** — Qwen3-ASR-1.7B（精准）/ 0.6B（轻量）
- 📖 **自定义词汇表** — CSV/TXT 导入 + 预置术语，提高专业词识别率
- 🎨 **录音波形** — 悬针竖随音量从「墨块留白」麦克风旁出现，向右滚动。
- 🪟 **原生 UI** — 设置和启动窗口使用纸白底色与「墨块留白」麦克风图标
- 🌐 **中英双语** — 界面语言自动检测
- **Windows 输入模式指示器** — 光标旁的「飞白」图标用紫色毛笔表示中文输入，紫色钢笔尖表示中文输入法的英文模式。独立英文键盘使用同一枚钢笔尖，颜色为更亮的青绿。图标随输入位置的深浅背景调整配色。`中?` 表示已选中中文输入法，但暂时读不到它的模式。应用未提供可用光标位置时，切换焦点或输入模式会在当前窗口右下角短暂显示提示。可在**设置 → 偏好 → 显示输入模式指示器**中开关。
- 🚀 **开机自启** — 一键开关
- 📦 **一键安装** — 下载即用

## 平台支持

| | Windows | macOS |
|---|---|---|
| 系统 | Windows 10 / 11 | macOS 13+ (Apple Silicon) |
| GPU | NVIDIA CUDA 12.8 | Apple MPS (Metal) |
| 默认快捷键 (PTT) | `CapsLock` | `右 ⌘` |
| 默认快捷键 (Toggle) | `Right Ctrl` | `Fn + F5` |
| 开机自启 | 注册表 | launchd |

## 系统要求

### Windows

| 项目 | 要求 |
|------|------|
| GPU | NVIDIA GPU，支持 CUDA 12.8（推荐 RTX 30 系以上）|
| 显存 | 1.7B 模型 ~4GB / 0.6B 模型 ~2GB |
| 磁盘 | ~5GB（含模型和依赖） |

### macOS

| 项目 | 要求 |
|------|------|
| 芯片 | Apple Silicon (M1 / M2 / M3 / M4) |
| 内存 | 建议 16GB |
| 磁盘 | ~5GB（含模型和依赖） |
| 权限 | 辅助功能 + 麦克风 |

> **⚠️ macOS 用户请使用 1.7B 模型。** 我们的[性能测试](results/benchmark.md)显示，在 Apple Silicon MPS 上 1.7B 比 0.6B 快 5-10 倍。

## 安装

### Windows

#### 方式 A：下载分发包（推荐）

1. 从 [Releases](https://github.com/bensenx/MoSheng/releases) 下载最新的 `MoSheng-vX.X.X-Windows.zip`
2. 解压到任意目录
3. 双击 `MoSheng.exe`
4. 首次运行会在 `%LOCALAPPDATA%\MoSheng\runtimes` 中准备当前用户的运行环境。之后即使解压到新目录，依赖相同的 CPU 或 CUDA 版本也会直接复用该环境。从旧版升级时，程序会优先使用本地缓存的依赖包。
5. 首次运行自动下载 ASR 模型（~3.4GB）

#### 方式 B：源码运行

```bash
git clone https://github.com/bensenx/MoSheng.git
cd MoSheng
uv run python main.py
```

### macOS

#### 方式 A：DMG 安装（推荐）

1. 从 [Releases](https://github.com/bensenx/MoSheng/releases) 下载最新的 `MoSheng-vX.X.X-macOS.dmg`
2. 打开 DMG，将 **MoSheng** 拖入 **Applications（应用程序）**
3. **首次启动：** 右键点击 MoSheng.app → **打开** → 点击 **打开**（Gatekeeper 一次性提示）
4. 授权**辅助功能**权限（系统设置 → 隐私与安全性 → 辅助功能）
5. 授权**麦克风**权限
6. 首次启动自动通过 [uv](https://docs.astral.sh/uv/) 安装 Python 依赖（约 3 分钟）
7. 首次启动自动下载 ASR 模型（~3.4GB）

> **安全提示：** MoSheng 未经 Apple 公证。首次打开时 macOS 会显示安全警告，右键 → 打开 即可绕过。也可在终端执行：
> ```bash
> xattr -cr /Applications/MoSheng.app
> ```

#### 方式 B：源码运行

```bash
git clone https://github.com/bensenx/MoSheng.git
cd MoSheng
uv run python main.py
```

## 性能测试

在 **Apple M4 / 16GB / macOS 15.3.1** 上的真实语音测试：

| 测试场景 | 1.7B | 0.6B |
|---------|------|------|
| 简单中文 | 1.06秒 ✅ | 3.43秒 ✅ |
| 日常对话 | 1.26秒 ✅ | 3.73秒 ✅ |
| 数字和时间 | 1.76秒 ✅ | 17.35秒 ⚠️ |
| 中英混合 | 1.58秒 ✅ | 16.40秒 ⚠️ |
| 技术术语 | 1.78秒 ✅ | 19.58秒 ⚠️ |
| 长句子 | 3.64秒 ✅ | 32.50秒 🐌 |
| 纯英文 | 1.22秒 ✅ | 12.01秒 ⚠️ |
| 语气标点 | 1.20秒 ✅ | 9.45秒 ⚠️ |

**→ 在 Apple Silicon 上，1.7B 比 0.6B 快 5-10 倍，准确率完全一致。**

完整报告：[results/benchmark.md](results/benchmark.md)

## 配置

右键系统托盘图标 → 「设置」打开设置窗口。

### 快捷键

| 模式 | Windows 默认 | macOS 默认 | 说明 |
|------|-------------|-----------|------|
| 按住录音 (PTT) | `CapsLock` | `右 ⌘` | 按住说话，松手识别 |
| 切换录音 | `Right Ctrl` | `Fn + F5` | 按一次开始，再按一次停止 |

快捷键可在设置中自定义。PTT 模式有 300ms 长按阈值，避免误触。

### 渐进式输入

启用后，说话停顿超过 0.8 秒自动注入已识别文本，无需等待说完。适合长段落输入。

### 声纹识别

启用后，只识别注册用户的声音。在设置中点击「注册声纹」，录制 3 段语音。

### 自定义词汇表

在 `~/.mosheng/vocabulary.csv` 中添加专业术语，每行一个，帮助提高识别率。

## 更新日志

### v1.4.3 · Windows

- 设置、录音浮窗和系统图标统一使用「墨块留白」。录音时「悬针竖」波形向右滚动，光标旁的「飞白」图标区分三种输入状态。
- 模型加载时可以把启动窗口最小化到任务栏，加载完成后窗口会自动关闭。

### v1.4.2 · Windows

- 不超过 2 秒的录音若被识别成整份生词表，墨声会去掉提示再识别一次。单独说一个生词时，仍照常使用词表辅助识别。

### v1.4.1 · Windows

- 登录 Windows 时，墨声在后台启动并进入托盘。手动打开时仍会显示加载进度。

### v1.4.0 · Windows

- 右键托盘图标可暂停听写并释放显存，中英文光标提示继续工作。游戏结束后，点击「恢复听写」即可。
- 双击麦克风托盘图标即可打开双语设置。
- 依赖相同的版本可复用本机运行环境，渐进听写减少了音频缓冲区的重复复制。

### v1.3.0

- **Silero VAD 语音活动检测** — 渐进式输入的静音检测从 RMS 阈值替换为 [Silero VAD](https://github.com/snakers4/silero-vad) 神经网络。无需针对不同麦克风调阈值，键盘打字不再误触发。
- **短句句号抑制** — 单词或简短修正（≤4 个有效字符）不再被强加句号。
- **简化设置** — 移除了静音阈值滑块（VAD 自动处理），仅保留静音时长设置。

### v1.2.0

- **双快捷键模式** — 按住录音和按键切换可同时启用，各自独立配置。
- **渐进式输入** — 说话停顿时自动注入已识别文本，无需等待说完。
- **文本处理** — 去除语气词（嗯/呃/um/uh…）和智能标点（分句转逗号，末尾加句号）。
- **钩子自动重装** — 定期重装键盘钩子，防止 Windows 静默移除。

---

## License

[MIT](LICENSE) © 2026 bensenx
