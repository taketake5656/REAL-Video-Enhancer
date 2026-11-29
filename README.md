# REAL Video Enhancer（日本語化フォーク）

**日本語** | [English](README.en.md)

> [!NOTE]
> このリポジトリは [TNTwise/REAL-Video-Enhancer](https://github.com/TNTwise/REAL-Video-Enhancer) の**日本語化フォーク**です。画面・ダイアログ・メッセージを日本語化し、設定タブに「言語（自動／日本語／English）」を追加しています。以下の内容は本家の README を訳したものです。

![Visitors](https://api.visitorbadge.io/api/visitors?path=https%3A%2F%2Fgithub.com%2FTNTwise%2FREAL-Video-enhancer%2F&countColor=%23263759)
[![pypresence](https://img.shields.io/badge/using-pypresence-00bb88.svg?style=for-the-badge&logo=discord&logoWidth=20)](https://github.com/qwertyquerty/pypresence)

![license](https://img.shields.io/github/license/tntwise/real-video-enhancer)
![Version](https://img.shields.io/badge/Version-2.4.1-blue)
![downloads_total](https://img.shields.io/github/downloads/tntwise/REAL-Video-Enhancer/total.svg?label=downloads%40total)
<a href="https://discord.gg/hwGHXga8ck">
      <img src="https://img.shields.io/discord/1041502781808328704?label=Discord" alt="Discord Shield"/></a>
<br/>
<a href="https://flathub.org/apps/io.github.tntwise.REAL-Video-Enhancer">
    <img src="https://dl.flathub.org/assets/badges/flathub-badge-en.svg" height="50px"/>
  </a>
<br/>
<strong> Steam で入手 </strong>
<br/>
[![Download on Steam](https://img.shields.io/badge/Steam-000000?style=for-the-badge&logo=steam&logoColor=white)](https://store.steampowered.com/app/4087640/)



<p align=center>
  <img src="https://github.com/TNTwise/REAL-Video-Enhancer/raw/2.0/icons/logo-v2.svg" width = "25%">
</p>

# 目次

* **[概要](#概要)**
* **[主な機能](#主な機能)**
* **[動作環境](#動作環境)**
* **[モデル](#モデル)**
  * [補間モデル](#補間モデル)
  * [アップスケールモデル](#アップスケールモデル)
* **[バックエンド](#バックエンド)**
* **[よくある質問](#よくある質問)**
  * [アプリ全般](#アプリ全般)
  * [TensorRT](#tensorrt-に関する質問)
  * [ROCm](#rocm-に関する質問)
  * [NCNN](#ncnn-に関する質問)
* **[クローン](#クローン)**
* **[ビルド](#ビルド)**
* **[Colab ノートブック](#colab-ノートブック)**
* **[クレジット](#クレジット)**
  * [人物](#人物)
  * [ソフトウェア](#ソフトウェア)
* **[支援](#支援本家の作者へ)**

# 概要

<strong>REAL Video Enhancer</strong> は、Linux 向けの Rife ESRGAN App を作り直して機能を強化したものです。Windows・Linux・MacOS でフレーム補間とアップスケールを手軽に使えるようにするアプリで、<a rel="noopener noreferrer" href="https://nmkd.itch.io/flowframes" target="_blank" >Flowframes</a> や <a rel="noopener noreferrer" href="https://github.com/mafiosnik777/enhancr" target="_blank">enhancr</a> といった古くなったソフトの代わりになります。

<p align=center>
  <img src="https://github.com/TNTwise/REAL-Video-Enhancer/blob/v2-main/screenshots/demo.png?raw=true" width = "100%">
</p>
<h1>主な機能</h1>
<ul>
  <li> Windows に対応。<strong>【注意】</strong>実行ファイルがトロイの木馬として検出されることがありますが、PyInstaller による誤検出です。</li>
  <li> Ubuntu 22.04 以降に対応（実行ファイル版・Flatpak 版）。20.04 でも動く場合がありますが、旧環境扱いです。</li>
  <li> MacOS 15 以降（arm / x86）に対応</li>
  <li> Discord RPC に対応（Discord のシステムパッケージ版・Flatpak 版）</li>
  <li> シーンチェンジ検出で、場面の切り替わりをくっきり保持</li>
  <li> 最後にレンダリングしたフレームのプレビュー表示</li>
  <li> TensorRT と NCNN により、多くの GPU で効率よく推論</li>
</ul>

# 動作環境
|  | 最低 | 推奨 |
|--|--|--|
| CPU | 2 コア x64 | 4 コア x64
| GPU | Vulkan 1.3 対応デバイス | Nvidia RTX GPU（20 シリーズ以降）
| VRAM | 4 GB（NCNN） | 8 GB（TensorRT）
| メモリ | 16 GB | 32 GB
| ストレージ | 空き 1 GB（NCNN） | 空き 16 GB（TensorRT）
| OS | Windows 10/11 64bit / MacOS 14 以降 | 最近の Linux ディストリビューション（Ubuntu 22.04 以降）

# モデル
### 補間モデル
| モデル | 作者 | リンク |
|--|--|--|
| RIFE 4.6,4.7,4.15,4.18,4.22,4.22-lite,4.25 | Hzwer | [Practical-RIFE](https://github.com/hzwer/Practical-RIFE)
| GMFSS | 98mxr | [GMFSS_Fortuna](https://github.com/98mxr/GMFSS_Fortuna)
| IFRNet | ltkong218 | [IFRnet](https://github.com/ltkong218/IFRNet)

### アップスケールモデル
| モデル | 作者 | リンク |
|--|--|--|
| 4x-SPANkendata | Crustaceous D | [4x-SPANkendata](https://openmodeldb.info/models/4x-SPANkendata)
| 4x-Nomos8k-SPAN series | Helaman | [4x-Nomos8k-SPAN series](https://openmodeldb.info/models/4x-Nomos8k-span-otf-strong)
| 2x-OpenProteus | SiroSky | [OpenProteus](https://github.com/Sirosky/Upscale-Hub/releases/tag/OpenProteus)
| 2x-AnimeJaNai V2 and V3 Sharp | The Database | [AnimeJanai](https://github.com/the-database/mpv-upscale-2x_animejanai)
| 2x-AniSD | SiroSky | [AniSD](https://github.com/Sirosky/Upscale-Hub/releases/tag/AniSD)
| AnimeSR | Tencent ARC | [AnimeSR](https://github.com/TencentARC/AnimeSR)

### 圧縮ノイズ除去モデル
| モデル | 作者 | リンク |
|--|--|--|
| DeH264 | Helaman | [1xDeH264_realplksr](https://github.com/Phhofm/models/releases/tag/1xDeH264_realplksr)

### ノイズ除去モデル
| モデル | 作者 | リンク |
|--|--|--|
| DRUnet | cszn | [DRUnet](https://github.com/cszn/DPIR)
| DnCNN | czsn | [DnCNN](https://github.com/cszn/DPIR)

# バックエンド
| バックエンド | 対応ハードウェア |
|--|--|
| TensorRT | NVIDIA RTX GPU
| PyTorch | CUDA 12.6 / ROCm 6.2 対応 GPU
| NCNN | Vulkan 1.3 対応 GPU

# よくある質問
### アプリ全般
| 質問 | 回答 |
|--|--|
| このアプリの目的は？ | 動画のフレーム補間（例：24 → 48FPS）とアップスケール（例：1920 → 3840）を、速く、効率よく、手軽に行うことです。
| インストールしたバックエンドが認識されないのはなぜ？ | REAL Video Enhancer は推論にポータブル版 Python と PIP を使っているため、インストールに失敗することがあります。Issue を作る前に、アプリを入れ直してみてください。

### TensorRT に関する質問
| 質問 | 回答 |
|--|--|
| 推論が始まるまで時間がかかるのはなぜ？ | TensorRT は推論の開始時に、使っているデバイスに合わせた最適化を行います。これは入力動画の解像度ごとに 1 回だけです。
| 最適化や推論が失敗するのはなぜ？ | いちばん多い原因は **VRAM 不足**です。CUDA か NCNN を使う以外に対処法はありません。

### ROCm に関する質問
| 質問 | 回答 |
|--|--|
| （何らかの）エラーが出るのはなぜ？ | ROCm は不具合が多いです。<a href="https://github.com/TNTwise/REAL-Video-Enhancer/wiki/ROCm-Help">ROCm Help</a> を参照してください。

### NCNN に関する質問
| 質問 | 回答 |
|--|--|
| （何らかの）Vulkan エラーが出るのはなぜ？ | たいていは OOM（メモリ不足）エラーで、性能の低い内蔵 GPU や古い GPU で起こります。代わりに <a href="https://github.com/TNTwise/REAL-Video-Enhancer-Colab">Colab ノートブック</a>を試してください。


# クローン
```
# 日本語化フォーク
git clone --recurse-submodules https://github.com/taketake5656/REAL-Video-Enhancer

# 本家（開発版）
git clone --recurse-submodules https://github.com/TNTwise/REAL-Video-Enhancer

# 本家（安定版）
git clone --recurse-submodules https://github.com/TNTwise/REAL-Video-Enhancer --branch 2.4.1
```
# ビルド

<p>対応しているビルド方法（3 種類）</p>
<p> - pyinstaller（Win / Mac に推奨）<br/>
    - cx_freeze（Linux に推奨）<br/>
    - nuitka（試験的）
</p>
<p>対応している Python のバージョン</p>
<p> - 3.10、3.11、3.12 <br/>
</p>

```
python3 build.py --build BUILD_OPTION --copy_backend
```

# Colab ノートブック
 <a href="https://github.com/tntwise/REAL-Video-Enhancer-Colab">Colab ノートブック</a>

# クレジット
### 人物
| 人物 | 貢献 | リンク |
|--|--|--|
| NevermindNilas | バックエンドや参考コードの提供、多くのプロジェクトでの協力 | https://github.com/NevermindNilas/
| Styler00dollar | RIFE ncnn モデル（4.1-4.5、4.7-4.12-lite）、Sudo Shuffle Span、シーン検出モデル | https://github.com/styler00dollar
| HolyWu | TensorRT エンジン生成コード、推論の最適化、RIFE のギザギザ線の修正 | https://github.com/HolyWu/
| Rick Astley | 素晴らしい音楽 | https://www.youtube.com/watch?v=dQw4w9WgXcQ

### ソフトウェア
| ソフトウェア | 用途 | リンク |
|--|--|--|
| FFmpeg | 動画・音声などのメディアを扱うマルチメディアフレームワーク | https://ffmpeg.org/
| QT | GUI フレームワーク | https://qt.io/
| FFMpeg Builds | ビルド済みの FFmpeg | Windows/Linux: https://github.com/BtbN/FFmpeg-Builds、MacOS: https://github.com/eko5624/mpv-mac
| PyTorch | ニューラルネットワークの推論（CUDA / ROCm / TensorRT） | https://pytorch.org/
| NCNN | ニューラルネットワークの推論（Vulkan） | https://github.com/tencent/ncnn
| RIFE | リアルタイム中間フロー推定によるフレーム補間 | https://github.com/hzwer/Practical-RIFE
| rife-ncnn-vulkan | NCNN と Vulkan によるフレーム補間の実装 | https://github.com/nihui/rife-ncnn-vulkan
| rife ncnn vulkan python | RIFE NCNN Vulkan の Python バインディング | https://github.com/media2x/rife-ncnn-vulkan-python
| GMFSS | GMFlow ベースのアニメ向けフレーム補間 | https://github.com/98mxr/GMFSS_Fortuna
| GIMM | モーションモデリングによる実写向けフレーム補間 | https://github.com/GSeanCDAT/GIMM-VFI
| ncnn python | NCNN Vulkan フレームワークの Python バインディング | https://pypi.org/project/ncnn
| Real-ESRGAN | アップスケール | https://github.com/xinntao/Real-ESRGAN
| SPAN | アップスケール | https://github.com/hongyuanyu/SPAN
| Spandrel | CUDA のアップスケールモデルのアーキテクチャ対応 | https://github.com/chaiNNer-org/spandrel
| ChaiNNer | モデルの倍率の判定 | https://github.com/chaiNNer-org/chainner
| cx_Freeze | Python スクリプトから単体の実行ファイルを作るツール（Linux 版） | https://github.com/marcelotduarte/cx_Freeze
| PyInstaller | Python スクリプトから単体の実行ファイルを作るツール（Windows / Mac 版） | https://github.com/pyinstaller/pyinstaller
| Feather Icons | オープンソースのアイコン集 | https://github.com/feathericons/feather
| PySceneDetect | Python 用のシーン切り替わり検出ライブラリ | https://github.com/Breakthrough/PySceneDetect/
| Python Standalone Builds | ポータブル版 Python による推論。別のプラットフォームへの移植に役立つ | https://github.com/indygreg/python-build-standalone |


# スター数の推移
[![Star History Chart](https://api.star-history.com/svg?repos=tntwise/real-video-enhancer&type=Date)](https://star-history.com/#tntwise/real-video-enhancer&Date)


# 支援（本家の作者へ）
 * [Ko-Fi](https://ko-fi.com/tntwise)
 * [Steam](https://store.steampowered.com/app/4382640/REAL_Video_Enhancer_Donation/)
