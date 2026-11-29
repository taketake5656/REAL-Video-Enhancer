"""日本語化フォーク：翻訳ファイルを更新する

使い方（リポジトリのルートで実行）:
    venv/Scripts/python.exe translations/update_translations.py

1. pyside6-lupdate で .ui と Python のソースから文字列を集め、translations/ja.ts を更新する
2. pyside6-lrelease で translations/ja.qm を作る

Python 側は QCoreApplication.translate("コンテキスト", "文字列") を使っているファイルだけを対象にする。
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.dirname(sys.executable)
TS = os.path.join("translations", "ja.ts")
QM = os.path.join("translations", "ja.qm")


def tool(name):
    return os.path.join(SCRIPTS, name + (".exe" if sys.platform == "win32" else ""))


def python_sources():
    files = ["REAL-Video-Enhancer.py"]
    for base, _, names in os.walk("src"):
        files += [os.path.join(base, n) for n in names if n.endswith(".py")]
    result = []
    for f in sorted(files):
        with open(f, encoding="utf-8") as fp:
            if "QCoreApplication.translate(" in fp.read():
                result.append(f)
    return result


def main():
    os.chdir(ROOT)
    sources = ["testRVEInterface.ui"] + python_sources()
    subprocess.run([tool("pyside6-lupdate"), *sources, "-ts", TS, "-no-obsolete"], check=True)
    subprocess.run([tool("pyside6-lrelease"), TS, "-qm", QM], check=True)


if __name__ == "__main__":
    main()
