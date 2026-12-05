"""Internationalization module for MoSheng (墨声)."""

import logging

logger = logging.getLogger(__name__)

_current_language: str = "zh"

SUPPORTED_LANGUAGES = {
    "zh": "中文",
    "en": "English",
}

_TRANSLATIONS: dict[str, dict[str, str]] = {
    "tray.pause_action": {"zh": "暂停听写，释放显存", "en": "Pause dictation and free GPU memory"},
    "tray.pause_after": {"zh": "本次听写完成后暂停", "en": "Pause after this dictation"},
    "tray.draining": {"zh": "墨声 · 等待听写完成…", "en": "MoSheng · Finishing dictation…"},
    "tray.releasing": {"zh": "墨声 · 正在释放显存…", "en": "MoSheng · Releasing GPU memory…"},
    "tray.paused": {"zh": "墨声 · 听写已暂停，模型已卸载", "en": "MoSheng · Dictation paused, models unloaded"},
    "tray.resume_action": {"zh": "恢复听写", "en": "Resume dictation"},
    "tray.resuming": {"zh": "墨声 · 正在恢复听写…", "en": "MoSheng · Preparing dictation…"},
    "tray.retry": {"zh": "重试恢复听写", "en": "Retry resuming dictation"},
    "tray.release_retry": {"zh": "重试释放显存", "en": "Retry releasing GPU memory"},
    "tray.resumed": {"zh": "听写已就绪", "en": "Dictation is ready"},
    # ---- main.py ----
    "error.title": {
        "zh": "MoSheng - 错误",
        "en": "MoSheng - Error",
    },
    "error.pytorch_load_failed": {
        "zh": "PyTorch 加载失败: {error}",
        "en": "Failed to load PyTorch: {error}",
    },
    "error.no_microphone": {
        "zh": "未检测到麦克风: {error}",
        "en": "No microphone detected: {error}",
    },
    "error.unhandled_exception": {
        "zh": "程序发生未处理的异常，请查看日志文件。",
        "en": "An unhandled exception occurred. Please check the log file.",
    },
    "error.model_download_failed": {
        "zh": "模型下载失败:\n{error}",
        "en": "Model download failed:\n{error}",
    },
    "splash.minimize": {"en": "Minimize", "zh": "最小化"},
    "splash.downloading_model": {
        "zh": "正在下载模型 {name}...",
        "en": "Downloading model {name}...",
    },
    "splash.download_progress": {
        "zh": "正在下载模型... {percent}%",
        "en": "Downloading model... {percent}%",
    },
    "splash.loading_asr_hint": {
        "zh": "首次加载或更换设备可能需要几分钟，请耐心等待",
        "en": "First load or device change may take a few minutes, please wait",
    },

    # ---- ui/app.py (WorkerThread) ----
    "splash.checking": {"en": "Checking the speech engine…", "zh": "正在检查识别引擎…"},
    "splash.warming": {"en": "Preparing the first dictation…", "zh": "正在准备首次听写…"},
    "worker.loading_verifier": {"en": "Loading speaker verification…", "zh": "正在加载声纹验证…"},
    "worker.verifier_load_failed": {"en": "Speaker verification unavailable. Save Settings to retry.", "zh": "声纹验证不可用。保存设置以重试。"},
    "worker.enroll_first": {"en": "Enroll your voice in Settings", "zh": "请先在设置中注册声纹"},
    "worker.verification_failed": {"en": "Speaker verification failed", "zh": "声纹验证失败"},
    "worker.recording_failed": {"en": "Recording failed. Check your microphone and try again.", "zh": "录音失败，请检查麦克风后重试。"},
    "worker.insertion_failed": {"en": "Could not paste the transcription", "zh": "无法粘贴识别结果"},
    "worker.no_content": {
        "zh": "未识别到内容",
        "en": "No content recognized",
    },
    "worker.too_short": {
        "zh": "录音太短",
        "en": "Recording too short",
    },
    "worker.recognition_failed": {
        "zh": "识别失败",
        "en": "Recognition failed",
    },

    # ---- ui/app.py (tray) ----
    "tray.ready": {
        "zh": "MoSheng - 就绪",
        "en": "MoSheng - Ready",
    },
    "tray.recording": {
        "zh": "MoSheng - 录音中",
        "en": "MoSheng - Recording",
    },
    "tray.recognizing": {
        "zh": "MoSheng - 识别中",
        "en": "MoSheng - Recognizing",
    },
    "tray.loading": {
        "zh": "MoSheng - 模型加载中",
        "en": "MoSheng - Loading model",
    },
    "tray.settings": {
        "zh": "设置",
        "en": "Settings",
    },
    "tray.quit": {
        "zh": "退出",
        "en": "Quit",
    },

    # ---- ui/overlay_window.py ----
    "overlay.recognizing": {
        "zh": "识别中...",
        "en": "Recognizing...",
    },
    "overlay.filtered": {
        "zh": "已过滤",
        "en": "Filtered",
    },
    "overlay.recording": {
        "zh": "录音中",
        "en": "Recording",
    },

    # ---- ui/settings_window.py ----
    "settings.tab_input": {"en": "Input", "zh": "输入"},
    "settings.tab_recognition": {"en": "Recognition", "zh": "识别"},
    "settings.tab_preferences": {"en": "Preferences", "zh": "偏好"},
    "overlay.inserted": {"en": "Text inserted", "zh": "已输入文字"},
    "overlay.loading": {"en": "Loading…", "zh": "正在加载…"},
    "overlay.error": {"en": "Dictation error", "zh": "听写出错"},
    "settings.title": {
        "zh": "MoSheng 设置",
        "en": "MoSheng Settings",
    },
    "settings.app_name": {
        "zh": "墨声",
        "en": "MoSheng",
    },
    "settings.subtitle": {
        "zh": "MoSheng \u00b7 本地智能语音输入",
        "en": "MoSheng \u00b7 Local Intelligent Voice Input",
    },
    "settings.language_label": {
        "zh": "界面语言",
        "en": "Language",
    },
    "settings.restart_hint": {
        "zh": "更改语言后需重启应用",
        "en": "Restart required after changing language",
    },
    "settings.restart_required": {
        "zh": "语言已更改，请重启应用以生效。\n\nLanguage changed. Please restart the app.",
        "en": "Language changed. Please restart the app.\n\n语言已更改，请重启应用以生效。",
    },
    # -- Hotkey section --
    "settings.hotkey_section": {
        "zh": "快捷键设置",
        "en": "Shortcuts",
    },
    "settings.hotkey_label": {
        "zh": "快捷键",
        "en": "Hotkey",
    },
    "settings.long_press_threshold": {
        "zh": "长按阈值",
        "en": "Long Press Threshold",
    },
    "settings.change_binding": {
        "zh": "修改绑定",
        "en": "Change Binding",
    },
    "settings.press_hotkey": {
        "zh": "请按下快捷键...",
        "en": "Press hotkey...",
    },
    "settings.waiting_input": {
        "zh": "等待输入...",
        "en": "Waiting for input...",
    },
    "settings.mode_label": {
        "zh": "录音模式",
        "en": "Recording Mode",
    },
    "settings.push_to_talk": {
        "zh": "按住录音",
        "en": "Push to Talk",
    },
    "settings.toggle_mode": {
        "zh": "按键切换",
        "en": "Toggle recording",
    },
    "settings.progressive_input": {
        "zh": "渐进式输入（停顿时自动输入已识别文本）",
        "en": "Type on pauses",
    },
    "settings.silence_duration": {
        "zh": "静音时长(秒)",
        "en": "Silence Duration (s)",
    },
    # -- ASR section --
    "settings.model_device_hint": {"en": "Model and device changes take effect after restart.", "zh": "更改模型或推理设备后需重启应用。"},
    "settings.asr_section": {
        "zh": "语音识别",
        "en": "Speech Recognition",
    },
    "settings.asr_model": {
        "zh": "ASR 模型",
        "en": "ASR Model",
    },
    "settings.device_label": {
        "zh": "推理设备",
        "en": "Inference Device",
    },
    # -- Audio input section --
    "settings.audio_section": {
        "zh": "音频输入",
        "en": "Audio Input",
    },
    "settings.microphone": {
        "zh": "麦克风",
        "en": "Microphone",
    },
    "settings.system_default": {
        "zh": "系统默认",
        "en": "System Default",
    },
    # -- Speaker verification section --
    "settings.speaker_section": {
        "zh": "声纹识别",
        "en": "Speaker Verification",
    },
    "settings.enable_speaker": {
        "zh": "启用声纹验证",
        "en": "Enable Speaker Verification",
    },
    "settings.speaker_hint": {
        "zh": "注册声纹后，将自动过滤其他人的语音输入。注意：极短的词语（不足 1 秒）可能因音频太短而被误过滤",
        "en": "After enrollment, voice input from others will be filtered. Note: Very short words (<1s) may be incorrectly filtered due to insufficient audio for verification",
    },
    "settings.enroll_voice": {
        "zh": "录制声纹",
        "en": "Enroll Voice",
    },
    "settings.enrolled_samples": {
        "zh": "已注册 ({count} 个样本)",
        "en": "Enrolled ({count} samples)",
    },
    "settings.enrolled": {
        "zh": "已注册",
        "en": "Enrolled",
    },
    "settings.not_enrolled": {
        "zh": "未注册声纹",
        "en": "Not Enrolled",
    },
    # -- Output section --
    "settings.output_section": {
        "zh": "输出设置",
        "en": "Output Settings",
    },
    "settings.sound_toggle": {
        "zh": "录音开始/结束提示音",
        "en": "Play sound on record start/stop",
    },
    "settings.sound_style_label": {
        "zh": "提示音",
        "en": "Notification Sound",
    },
    "settings.sound_style_bell": {
        "zh": "铃声",
        "en": "Bell",
    },
    "settings.sound_style_chime": {
        "zh": "风铃",
        "en": "Chime",
    },
    "settings.sound_style_soft": {
        "zh": "轻柔",
        "en": "Soft",
    },
    "settings.sound_style_off": {
        "zh": "关闭",
        "en": "Off",
    },
    "settings.overlay_toggle": {
        "zh": "显示悬浮状态窗口",
        "en": "Show status overlay",
    },
    "settings.input_mode_badge": {
        "zh": "显示输入模式指示器",
        "en": "Show input mode indicator",
    },
    "settings.restore_clipboard": {
        "zh": "粘贴后恢复剪贴板",
        "en": "Restore clipboard",
    },
    # -- Vocabulary section --
    "settings.vocab_section": {
        "zh": "自定义词汇",
        "en": "Custom Vocabulary",
    },
    "settings.vocab_toggle": {
        "zh": "启用生词辅助识别",
        "en": "Use custom vocabulary",
    },
    "settings.vocab_hint": {
        "zh": "在 CSV 文件中添加专业术语、人名等，每行一个词汇",
        "en": "Add terms, names, etc. in CSV file (one per line)",
    },
    "settings.vocab_count": {
        "zh": "已收录 {count} 个词汇",
        "en": "{count} terms loaded",
    },
    "settings.open_vocab": {
        "zh": "打开词汇表",
        "en": "Open Vocabulary File",
    },
    "settings.vocab_file_header": {
        "zh": "# 每行一个词汇（专业术语、人名等），帮助语音识别更准确\n",
        "en": "# One term per line (technical terms, names, etc.) to improve recognition accuracy\n",
    },
    # -- General --
    "settings.general_section": {
        "zh": "通用",
        "en": "General",
    },
    "settings.autostart": {
        "zh": "开机自动启动",
        "en": "Start at login",
    },
    "settings.autostart_hint": {
        "zh": "登录 Windows 时自动启动墨声",
        "en": "Automatically start MoSheng when you log in",
    },
    "settings.restart_required_model": {
        "zh": "ASR 模型已更改，需要重启应用生效。\nThe ASR model has changed. Please restart to apply.",
        "en": "ASR 模型已更改，需要重启应用生效。\nThe ASR model has changed. Please restart to apply.",
    },
    # -- Buttons --
    "settings.save": {
        "zh": "保存",
        "en": "Save settings",
    },
    "settings.cancel": {
        "zh": "取消",
        "en": "Cancel",
    },

    # ---- ui/enrollment_dialog.py ----
    "enrollment.title": {
        "zh": "声纹注册",
        "en": "Voice Enrollment",
    },
    "enrollment.instruction": {
        "zh": "请在安静环境下录制 3 段语音样本",
        "en": "Please record 3 voice samples in a quiet environment",
    },
    "enrollment.sample_n": {
        "zh": "样本 {n}",
        "en": "Sample {n}",
    },
    "enrollment.prompt_1": {
        "zh": "请自然地说一段话，例如：今天天气真不错，适合出去散步。",
        "en": "Please speak naturally, e.g.: The weather is really nice today, perfect for a walk.",
    },
    "enrollment.prompt_2": {
        "zh": "请继续说一段话，例如：我正在使用墨声语音输入工具。",
        "en": "Please continue speaking, e.g.: I am using MoSheng voice input tool.",
    },
    "enrollment.prompt_3": {
        "zh": "最后一段，例如：声音化为笔墨，记录每一个想法。",
        "en": "Last one, e.g.: Voice turns to ink, recording every thought.",
    },
    "enrollment.start_recording": {
        "zh": "开始录制",
        "en": "Start Recording",
    },
    "enrollment.stop_recording": {
        "zh": "停止录制",
        "en": "Stop Recording",
    },
    "enrollment.recording": {
        "zh": "正在录制...",
        "en": "Recording...",
    },
    "enrollment.too_short": {
        "zh": "录音太短（至少 {seconds} 秒），请重试",
        "en": "Recording too short (min {seconds}s), please retry",
    },
    "enrollment.sample_done": {
        "zh": "样本 {n} 录制完成",
        "en": "Sample {n} recorded",
    },
    "enrollment.processing": {
        "zh": "正在处理声纹...",
        "en": "Processing voiceprint...",
    },
    "enrollment.failed": {
        "zh": "注册失败: {error}",
        "en": "Enrollment failed: {error}",
    },

    # -- Text processing section --
    "settings.text_processing_section": {
        "zh": "文本处理",
        "en": "Text Processing",
    },
    "settings.remove_fillers": {
        "zh": "去除语气词（嗯、啊、um、uh…）",
        "en": "Remove filler words",
    },
    "settings.smart_punctuation": {
        "zh": "智能标点",
        "en": "Smart punctuation",
    },
    "settings.smart_punct_hint": {"en": "During progressive input, pauses separate clauses and the last sentence keeps its period.", "zh": "渐进式输入时，分句之间使用逗号，末句保留句号。"},

    # ---- core/speaker_verifier.py ----
    "verifier.model_not_loaded": {
        "zh": "模型未加载",
        "en": "Model not loaded",
    },
    "verifier.samples_too_different": {
        "zh": "样本 {i} 和 {j} 的声纹差异过大 (相似度: {score})，请在安静环境下重新录制",
        "en": "Samples {i} and {j} are too different (similarity: {score}). Please re-record in a quiet environment",
    },
    "verifier.enrollment_success": {
        "zh": "声纹注册成功",
        "en": "Voice enrollment successful",
    },
}


def set_language(lang: str) -> None:
    """Set the active language."""
    global _current_language
    if lang not in SUPPORTED_LANGUAGES:
        logger.warning("Unsupported language '%s', falling back to 'zh'", lang)
        lang = "zh"
    _current_language = lang
    logger.info("Language set to: %s", lang)


def get_language() -> str:
    """Return the current active language code."""
    return _current_language


def detect_system_language() -> str:
    """Auto-detect system locale, return 'en' or 'zh' (default)."""
    try:
        from PySide6.QtCore import QLocale
        locale_name = QLocale.system().name()
        if locale_name.startswith("en"):
            return "en"
    except Exception:
        pass
    return "zh"


def init_language(settings_manager) -> None:
    """Initialize language from settings, or auto-detect on first run."""
    saved = settings_manager.get("language", default=None)
    if saved and saved in SUPPORTED_LANGUAGES:
        set_language(saved)
    else:
        detected = detect_system_language()
        set_language(detected)
        settings_manager.set("language", detected)
        settings_manager.save()


def tr(key: str, **kwargs) -> str:
    """Look up a translated string by key, with optional format parameters.

    Usage:
        tr("settings.vocab_count", count=42)
        tr("enrollment.too_short", seconds=3)
    """
    entry = _TRANSLATIONS.get(key)
    if entry is None:
        logger.warning("Missing translation key: '%s'", key)
        return key

    text = entry.get(_current_language)
    if text is None:
        text = entry.get("zh", key)

    if kwargs:
        try:
            text = text.format(**kwargs)
        except (KeyError, IndexError):
            logger.warning("Format error for key '%s' with kwargs %s", key, kwargs)

    return text
