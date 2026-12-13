# 研究一覧

[表紙](../README.md)

公開の推奨度は、研究内容ごとの公開方針案を示す。この一覧と各資料は同じリポジトリで管理する。

| 研究内容 | 公開の推奨度 | 研究上の価値 |
| --- | :---: | --- |
| [意味同一性の考察](semantic-identity.md) | ◎ | 基礎理論 |
| [人工社会シミュレーション2,070試行](../experiments/artificial-society/README.md) | ◎ | 協調と資源集中の検証 |
| [判断継承実験](../experiments/README.md) | ◎ | 過去の判断と新証拠の関係 |
| [ローカルLLMとクラウドAIの比較](../experiments/model-comparison/README.md) | ◎ | モデルへの依存性 |
| [AUTOSAR文書横断実験](../experiments/model-comparison/README.md#autosar文書横断実験) | ◎ | 知識構造と根拠取得の関係 |
| [AIによる反証レビュー実験](../experiments/critique-review/README.md) | ◎ | AIの自己検証能力の限界 |
| [Qwen4・Qwen3.8比較](../experiments/local-llm-comparison/README.md) | ○ | 推論性能と回答品質の関係 |

判断継承実験の追加分析は [回復後の集計期間を変えた研究ノート](../experiments/recovery-window/README.md) を参照。ローカルLLMとクラウドAIの比較とAUTOSAR文書横断実験は、一部の試行を共有する。モデルと資料の提示方法という二つの観点から読む。

## 第2回研究報告

上の人工社会と判断継承を詳しく調べた三つのノート。実験の重複を避けるため、同じ試行を合計に足していない。

- [備蓄の偏りと順位の持続](../experiments/second-report/rank.md) ／ 順位追跡120試行のうち30試行の個体別記録を再集計。当初の仮説判定と、後から調べた短期の相関を区別した。
- [供給と不足](../experiments/second-report/access.md) ／ 追加検証240試行で、供給量・採取・交換の組み合わせを比較した。
- [正解と引用](../experiments/second-report/evidence.md) ／ 初回20回答、既掲載の12回答、主比較後の診断2回答を分けて再採点した。

## 第3回研究報告

[指標が改善したとき、何が改善したのか](../experiments/third-report/README.md) ／ 2026年12月のまとめ。以下の6項目は既存試行の再分析と考察。◎は公開候補としての推奨度で、証拠の強さや検証の完了を表すものではない。

| 研究内容 | 公開の推奨度 | 今回確かめたこと |
| --- | :---: | --- |
| [資源へのアクセス改善と備蓄の偏りの拡大](../experiments/third-report/README.md#1-交換範囲と備蓄の偏り) | ◎ | 供給2条件のそれぞれで30組すべてが同じ方向に変化 |
| [資源順位の短期的な持続性](../experiments/third-report/README.md#2-備蓄順位を測る起点) | ◎ | 観測開始時点を変えて短期の対応を再確認 |
| [AIの独立回答と反証レビュー](../experiments/third-report/README.md#3-初稿と独立回答と反証レビュー) | ◎ | 初稿と比べ独立回答の採用案は誤から正が1件、正から誤が2件 |
| [判断記録の構造化は常に有効か](../experiments/third-report/README.md#4-判断記録の形式と保留) | ◎ | Markdown 8/8、構造化7/8。差が出たのは有効な追試が14組の事例 |
| [仮説の棄却と研究方針の変更履歴](../experiments/third-report/README.md#5-仮説を棄却した後に何を変えたか) | ◎ | 事前基準、観測、次の比較を時系列で整理 |
| [AI研究における再現性と評価方法](../experiments/third-report/README.md#6-何を再現しどう評価するか) | ◎ | 再集計できる範囲と、独立した追試が必要な範囲を整理 |

## これから検証する問い

- [別のAIは途中の研究をどこから再開できるか](handoff-between-models.md) ／ 設計文書に判断履歴を足すと、理由の再現や人間の介入回数はどう変わるか。
