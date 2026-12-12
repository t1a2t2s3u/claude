# office/

オフィスボード（https://claude.ai/code/artifact/c7d8805a-a816-41b8-b2f8-f8c401d90f6c）の
ページソース。同じ URL に republish すれば切り替えられる。

- `office-v2.html` — カード型新デザイン（**現在公開中**。2026-12-12 オーナー承認、jarvis 作成、同日 republish）。
  上から順に: 各ボードへのリンク → **「🔔 あなたの番」**（db の `inbox/*` で
  status が open のもの。返事札コピー・📋投稿文コピー・「済み」で status:done
  更新はマップ版と同じ）→ **「👥 社員の様子」**（15人を部署ごとに色分けした
  カード。状態 稼働中/待機/要確認、今の報告、最終稼働時刻、状態で絞り込み可）
  → **「📌 タスク」**（db の `today/*` 最新を優先高=🔴最上位に並べ替え＋
  `office/stats`）→ **「🕘 最近の動き」**（db の `activity` 時系列）→
  「🗓 本業 更新スケジュール」（db の `schedule/*` と `office/schedule` の
  新しい方）。db スキーマは既存のまま変更なし。更新は同じ URL に republish
  （Artifact ツールのあるセッションから。capabilities は `db`）。
- `office-map.html` — 見下ろし型マップ版（前バージョン。2026-12-12 まで公開。**これで republish すると旧デザインに戻る**）。上から順に:
  各ボードへのリンク → **「📌 今日やること」**（db の `today/*` の最新。
  秘書が毎朝のブリーフィングと同時に重要な順で更新）→ **「あなたの番」**（db の `inbox/*` で status が
  open のもの。返事の札を押すとコピー、📋 で投稿文コピー、「済み」で
  ページが status:done に更新）→ マップ（キャラをタップで詳細）→
  「本業 更新スケジュール」欄（初期値は `seo/schedule.md` の要約。db の
  `schedule/*` と `office/schedule` のうち updated_at が新しいものを表示）。
  キャラは出勤時刻の約2時間前（人により±30分）にドアから出社し、待機中は
  歩き回り、稼働中は自席で作業、出勤から2時間（または最後の報告から1時間）
  たつと帰る。不在の社員はマップ下の一覧に出社予定とともに表示。
- `office-cards.html` — 部署別カード版（前々バージョン）。スマホでの可読性重視。

いずれも同じ db（employees / activity / office/stats）を読む。マップ版は
担当者の状態に、`employees/<id>` より新しい `activity` の同名エントリがあれば
そちらを使う（ツールからは既存ドキュメントを更新できないため）。

その他のボードのソース:

- `blog-board.html` — 辰弥塗装工業 ブログ記事ボード
  （https://claude.ai/code/artifact/f489999f-7e8e-4453-984a-3a193aab70fd）。
  塗装ブログライターが記事ごとにカードを追加し、同じURLに republish する。
- `finishing-sheet.html` — 仕上げ質問シート
  （https://claude.ai/code/artifact/a2022666-784a-45e2-b650-c67103b3d4df）。
- `product-board.html` — 企画ボード
  （https://claude.ai/artifact/HKPwK3npkyC3XTYYjziMHU）。企画リサーチャーが
  毎週の稼働後に `product/pipeline.md` と `product/reports/` の最新から
  書き直し、同じURLに republish する。オフィスボードのリンク列と、
  マップで企画リサーチャーをタップした詳細から開ける。
- `photo-notebook.html` — 現場写真庫（https://claude.ai/artifact/AX7QcYyqznpZ1vxoJRnqBz 、
  旧「ブログ写真ノート」を 2026-11-26 に改良）。オーナーがスマホから写真を入れると、
  ページが長辺1600pxの JPEG に描き直して（位置情報などの撮影データは消える）
  artifact の assets に保存し、db の `photos/<id>` に工程・部位を記録する
  （2026-12-12 に撮影日・地域・掲載許可の項目を廃止。写り込み確認もオーナー入力をやめ、
  新規写真は `clear: pending`＝ジャービス確認待ちで入り、ジャービスが確認して
  `clear`／`crop` を記録する。使ってよいのは確認済み `clear` のみ）。下段は撮ってほしい写真のリスト（db の `shots/<id>`）。
  capabilities は `db` と `assets`。スタッフ側の使い方は `seo/photo-requests.md` の「現場写真庫」。
