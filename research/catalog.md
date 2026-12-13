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

## これから検証する問い

- [別のAIは途中の研究をどこから再開できるか](handoff-between-models.md) ／ 設計文書に判断履歴を足すと、理由の再現や人間の介入回数はどう変わるか。
