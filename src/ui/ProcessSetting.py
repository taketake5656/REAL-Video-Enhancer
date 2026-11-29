"""日本語化フォーク：処理タブの選択を次回の起動に引き継ぐ

- 保存先は settings.txt と同じフォルダの process_settings.txt（1 行に「キー,値」）。
  本家の Settings クラスには入れない（「設定のリセット」で戻らないように、また本家のコードを変えないため）。
- 値を変えたらすぐ保存し、起動時に前回の値へ戻す。
- 前回のモデルなどが一覧にないときは、その項目だけ初期値のままにする。
"""
import os

from ..Util import currentDirectory, log

# 戻す順番が大事：バックエンド → モデル（バックエンドを変えると一覧が作り直される）
# → チェックボックス → 倍率（上限がモデルで決まるので最後）
COMBO_BOXES = (
    "backendComboBox",
    "interpolateModelComboBox",
    "upscaleModelComboBox",
    "denoiseModelComboBox",
    "deblurModelComboBox",
    "decompressModelComboBox",
    "tileSizeComboBox",
)
CHECK_BOXES = (
    "interpolateCheckBox",
    "upscaleCheckBox",
    "denoiseCheckBox",
    "deblurCheckBox",
    "decompressCheckBox",
    "sloMoModeCheckBox",
    "tilingCheckBox",
    "ensembleCheckBox",
    "dynamicScaledOpticalFlowCheckBox",
)
SPIN_BOXES = (
    "interpolationMultiplierSpinBox",
    "upscaleScaleSpinBox",
)


def processSettingsFile() -> str:
    return os.path.join(currentDirectory(), "process_settings.txt")


def readProcessSettings() -> dict:
    settings = {}
    try:
        with open(processSettingsFile(), "r", encoding="utf-8") as f:
            for line in f:
                key, sep, value = line.rstrip("\r\n").partition(",")
                if sep:
                    settings[key] = value
    except OSError:
        pass
    return settings


def writeProcessSettings(settings: dict):
    try:
        with open(processSettingsFile(), "w", encoding="utf-8") as f:
            for key, value in settings.items():
                f.write(f"{key},{value}\n")
    except OSError as e:
        log(f"Failed to write process settings: {e}")


class ProcessSetting:
    def __init__(self, parent):
        self.parent = parent
        self.restoring = False

    def widget(self, name):
        return getattr(self.parent, name, None)

    def currentValues(self) -> dict:
        values = {}
        for name in COMBO_BOXES:
            w = self.widget(name)
            if w is not None:
                values[name] = w.currentText()
        for name in CHECK_BOXES:
            w = self.widget(name)
            if w is not None:
                values[name] = str(w.isChecked())
        for name in SPIN_BOXES:
            w = self.widget(name)
            if w is not None:
                values[name] = str(w.value())
        return values

    def save(self, *_):
        if not self.restoring:
            writeProcessSettings(self.currentValues())

    def restore(self):
        saved = readProcessSettings()
        if not saved:
            return
        self.restoring = True
        try:
            for name in COMBO_BOXES:
                w = self.widget(name)
                if w is not None and name in saved:
                    index = w.findText(saved[name])
                    if index >= 0:
                        w.setCurrentIndex(index)
            for name in CHECK_BOXES:
                w = self.widget(name)
                if w is not None and saved.get(name) in ("True", "False"):
                    w.setChecked(saved[name] == "True")
            # 表示の切り替えと倍率の上限を、チェックボックスとモデルに合わせる
            try:
                self.parent.updateVideoGUIDetails()
            except Exception as e:
                log(f"Failed to update GUI after restoring process settings: {e}")
            for name in SPIN_BOXES:
                w = self.widget(name)
                if w is not None and name in saved:
                    try:
                        w.setValue(float(saved[name]))
                    except ValueError:
                        pass
        finally:
            self.restoring = False

    def connect(self):
        for name in COMBO_BOXES:
            w = self.widget(name)
            if w is not None:
                w.currentIndexChanged.connect(self.save)
        for name in CHECK_BOXES:
            w = self.widget(name)
            if w is not None:
                w.toggled.connect(self.save)
        for name in SPIN_BOXES:
            w = self.widget(name)
            if w is not None:
                w.valueChanged.connect(self.save)


def addProcessSetting(parent):
    """処理タブの選択を前回の値に戻し、以後は変更のたびに保存する"""
    if not getattr(parent, "anyBackendsInstalled", False):
        return None
    processSetting = ProcessSetting(parent)
    processSetting.restore()
    processSetting.connect()
    parent.processSetting = processSetting
    return processSetting
