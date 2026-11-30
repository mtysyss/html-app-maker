# HTMLAppTool

ローカルの `.html` ファイルをドラッグ＆ドロップ（またはファイル選択）するだけで、OS設定のデフォルトブラウザのアプリモード（アドレスバーなしの独立ウィンドウ）で起動する専用デスクトップアイコンを自動生成するクロスプラットフォームツールです。

AIで作成した単一 HTML の計算シミュレーターや便利ツールを、ネイティブアプリのような感覚でデスクトップに並べて起動できます。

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

## 注意事項

- **元の HTML ファイルは削除・移動しない**
  デスクトップに生成されるアイコンは、変換元のローカル `.html` ファイルへのパスを参照して起動します。元の `.html` ファイルを削除したり別のフォルダへ移動したりすると、アイコンから開けなくなる（エラーや白紙画面になる）ため、削除しないフォルダに保管してからアプリ化してください。
- **外部ファイル（画像・CSS・JS）の相対パスに注意**
  単一の `.html` ファイルであればそのまま動作しますが、外部の画像や CSS・JavaScript ファイルを相対パスで読み込んでいる HTML の場合は、それらも元のフォルダ構成のまま一緒に保管しておく必要があります。
- **ブラウザのインストール状況による表示の違い**
  Chromium 系ブラウザ（Google Chrome、Microsoft Edge、Brave、Vivaldi、Arc、Chromium）がインストールされている場合はアドレスバーなしの独立ウィンドウ（`--app` モード）で開きますが、Firefox や Safari のみの環境では通常ウィンドウ（またはツールバー非表示表示）での起動になります。
- **初回起動時のセキュリティ確認（macOS / Ubuntu）**
  未署名のスクリプト・ランチャーとして生成されるため、初回起動時のみ OS 標準のセキュリティ確認（「開く」の許可や「起動を許可する（Allow Launching）」の選択）が必要です。
- **macOS での移動制限（AppTranslocation 対策）**
  ダウンロード直後のフォルダ内から `HTMLAppTool.app` を直接実行すると、macOS のセキュリティ仕様により読み取り専用の一時領域で動作し正常に作成できない場合があります。必ず「デスクトップ」または「アプリケーション」フォルダへ移動してから使用してください。
- **ブラウザの `localStorage` / データ保存について**
  アプリモードで開いたローカル HTML（`file://`）は、通常のブラウザと同じプロファイル・保存領域を使用します。ブラウザの閲覧履歴やサイトデータを削除すると、HTML ツール内に保存した設定値などもリセットされる場合があります。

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