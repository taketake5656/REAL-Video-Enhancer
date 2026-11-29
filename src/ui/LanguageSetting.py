"""日本語化フォーク：表示言語の設定

- 設定は settings.txt と同じフォルダの language.txt に保存する（auto / ja / en）。
  本家の Settings クラスには入れない（「設定のリセット」で戻らないように、また本家のコードを変えないため）。
- 翻訳は起動時に読み込むので、変更は再起動後に反映される。
- 設定タブ（RVE Settings）の行は .ui ではなくここで差し込む（本家の .ui を変えないため）。
"""
import os
import sys

from PySide6.QtCore import QCoreApplication, QLibraryInfo, QLocale, QTranslator
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QComboBox, QHBoxLayout, QLabel, QSizePolicy, QSpacerItem, QWidget

from ..Util import currentDirectory, log

LANGUAGES = (
    # (保存する値, 表示名)  表示名の「Auto」だけ翻訳する
    ("auto", None),
    ("ja", "日本語"),
    ("en", "English"),
)


def languageFile() -> str:
    return os.path.join(currentDirectory(), "language.txt")


def readLanguage() -> str:
    try:
        with open(languageFile(), "r", encoding="utf-8") as f:
            value = f.read().strip()
    except OSError:
        return "auto"
    return value if value in [code for code, _ in LANGUAGES] else "auto"


def writeLanguage(value: str):
    try:
        with open(languageFile(), "w", encoding="utf-8") as f:
            f.write(value + "\n")
    except OSError as e:
        log(f"Failed to write language setting: {e}")


def useJapanese() -> bool:
    language = readLanguage()
    if language == "auto":
        return QLocale.system().language() == QLocale.Language.Japanese
    return language == "ja"


def loadTranslation(app):
    """言語の設定に従って translations/ja.qm（と Qt 本体の訳）を読み込む"""
    if not useJapanese():
        return
    # Qt 本体の標準ボタン（Yes / No など）の訳
    qt_translator = QTranslator(app)
    if qt_translator.load("qtbase_ja", QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)):
        app.installTranslator(qt_translator)
    # アプリの訳（exe 化したときは _MEIPASS の下）
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    base_dir = getattr(sys, "_MEIPASS", root)
    translator = QTranslator(app)
    if translator.load(os.path.join(base_dir, "translations", "ja.qm")):
        app.installTranslator(translator)


def addLanguageSetting(parent):
    """設定タブの「RVE Settings」に「言語」の行を追加する"""
    container = QWidget(parent.GUIOptionsContainer)
    container.setObjectName("languageSettingContainer")
    layout = QHBoxLayout(container)
    layout.setSpacing(0)
    layout.setContentsMargins(0, 0, 0, 0)

    label = QLabel(QCoreApplication.translate("LanguageSetting", "Language"), container)
    font = QFont()
    font.setPointSize(12)
    label.setFont(font)
    layout.addWidget(label)
    layout.addItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))

    combo = QComboBox(container)
    combo.setObjectName("language")
    for code, name in LANGUAGES:
        combo.addItem(name or QCoreApplication.translate("LanguageSetting", "Auto"), code)
    combo.setCurrentIndex(max(0, combo.findData(readLanguage())))
    layout.addWidget(combo)

    def changed(_index):
        writeLanguage(combo.currentData())
        from .QTcustom import NotificationOverlay

        NotificationOverlay(
            QCoreApplication.translate("LanguageSetting", "The language will change after restarting."),
            parent,
            timeout=2500,
        )

    combo.currentIndexChanged.connect(changed)

    # 「Discord Rich Presence」の行の下に入れる
    gui_layout = parent.GUIOptionsContainer.layout()
    index = gui_layout.indexOf(parent.discordRPCSettingsContainer)
    gui_layout.insertWidget(index + 1 if index >= 0 else gui_layout.count(), container)
    parent.language = combo
    return combo
