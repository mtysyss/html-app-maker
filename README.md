# HTMLAppTool

ローカルの `.html` ファイルをドラッグ＆ドロップ（またはファイル選択）するだけで、OS設定のデフォルトブラウザのアプリモード（アドレスバーなしの独立ウィンドウ）で起動する専用デスクトップアイコンを自動生成するクロスプラットフォームツールです。

生成AI（Gemini や ChatGPT など）で作成した単一 HTML の計算シミュレーターや便利ツールを、ネイティブアプリのような感覚でデスクトップに並べて起動できます。

## 主な特徴

- **ドラッグ＆ドロップ / ファイル選択で即アプリ化**
  デスクトップに配置した `HTMLAppTool` に `.html`（または `.htm`）ファイルをドロップするか、ダブルクリックしてファイルを選択すると、その HTML 専用の起動アイコンがデスクトップに自動生成され、そのまま独立ウィンドウで立ち上がります。
- **デフォルトブラウザの自動判定**
  OS で既定に設定されているブラウザ（Google Chrome、Microsoft Edge、Brave、Vivaldi、Arc、Chromium、Safari、Firefox など）を自動判定して起動します。
  - Chromium 系ブラウザ：アドレスバーなしの `--app` モードで起動
  - Safari（macOS で Chromium 系がない場合）：ページを開いたあとツールバーを自動で非表示化
- **追加ランタイムの事前インストール不要（3OS 対応）**
  各 OS に標準搭載されている機能のみで完結するよう設計しているため、開発環境（Python など）を別途インストールしていない一般的な PC でも解凍してすぐに利用できます。
  - **macOS**: 標準の AppleScript / JXA（JavaScript for Automation）のみで動作
  - **Windows**: 標準の PowerShell / WScript / .NET Framework のみで動作
  - **Ubuntu**: Ubuntu Desktop 標準の Python 3 / Zenity のみで動作
- **専用アイコンの自動付与＆自由なカスタマイズ**
  ツール本体および生成されるアプリには専用アイコンが自動設定されます。作成後に各 OS の標準機能（「情報を見る」「プロパティ」など）から好きな画像へ変更することも可能です。

---

## ダウンロード

[Releases ページ](https://github.com/mtysyss/html-app-maker/releases) から、お使いの OS に対応した ZIP ファイルをダウンロードしてください。

- **macOS 用**: `HTMLAppTool_macOS.zip`
- **Windows 用**: `HTMLAppTool_Windows.zip`
- **Ubuntu (Linux) 用**: `HTMLAppTool_Ubuntu.zip`

---

## 使い方

### 1. macOS の場合（`HTMLAppTool_macOS.zip`）
1. `HTMLAppTool_macOS.zip` を解凍し、`HTMLAppTool.app` を **デスクトップ** または **「アプリケーション」フォルダ** へ移動します。
2. **初回のみ**、アイコンを右クリック（または `Control` + クリック）＞「開く」から Gatekeeper のセキュリティ解除を行います（表示されない場合は「システム設定」＞「プライバシーとセキュリティ」の「このまま開く」をクリック）。
3. `.html` ファイルを `HTMLAppTool.app` にドラッグ＆ドロップ（またはダブルクリックしてファイル選択）すると、デスクトップに `<HTMLファイル名>.app` が生成され、独立ウィンドウで起動します。

### 2. Windows の場合（`HTMLAppTool_Windows.zip`）
1. `HTMLAppTool_Windows.zip` を任意のフォルダに解凍します。
2. フォルダ内の `install_windows.bat` をダブルクリックします（デスクトップに専用アイコン付きの `HTMLAppTool` ショートカットが作成されます）。
3. `.html` ファイルをデスクトップの `HTMLAppTool` にドラッグ＆ドロップ（またはダブルクリックしてファイル選択）すると、デスクトップに専用ショートカット（`.lnk`）が作成され起動します。

### 3. Ubuntu (Linux) の場合（`HTMLAppTool_Ubuntu.zip`）
1. `HTMLAppTool_Ubuntu.zip` を解凍します。
2. ファイル・ブラウザで解凍したフォルダを開き、`install_ubuntu.sh` を右クリックして **「プログラムとして実行」** をクリックします（デスクトップに `HTMLAppTool` アイコンが作成されます）。
3. デスクトップに作成された `HTMLAppTool` アイコンを右クリック ＞ **「起動を許可する（Allow Launching）」** を 1 回選択します。
4. アイコンをダブルクリックして `.html` ファイルを選択すると、デスクトップに専用ランチャー（`.desktop`）が生成され起動します。

---

## 開発者向け：配布パッケージのビルド方法

リポジトリ内のソースコードから 3OS 用の配布 ZIP を再生成する場合は、macOS 環境で以下を実行します（ビルド時のアイコン生成のみ `/usr/bin/python3` と `sips` / `iconutil` を使用します）。

```bash
./build.sh
```

実行後、`dist/` ディレクトリに以下の 3 ファイルが出力されます。
- `dist/HTMLAppTool_macOS.zip`
- `dist/HTMLAppTool_Windows.zip`
- `dist/HTMLAppTool_Ubuntu.zip`

## ライセンス

[MIT License](LICENSE)

---

※ 記載されている会社名、OS名、ブラウザ名および製品名は、各社の商標または登録商標です。