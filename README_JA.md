# 正方格子の no-three-in-line 問題

$n\times n$ の整数格子から、どの3点も一直線上に並ばないように、何点を選べるでしょうか。1975年、Hall、Jackson、Sudbery、Wild は少なくとも $(3/2-o(1))n$ 点を選べることを示しました。この**AI支援による未査読の原稿**は、定理1.1を前提に、**十分大きいすべての整数 $n$ で少なくとも $\lceil 1.55045n\rceil$ 点**を選べると主張しています。[1975年の原論文](https://www.sciencedirect.com/science/article/pii/0097316575900436) · [1.55045 の証明と検算手順](docs/paper/triangle-155045/README.md) · [English](README.md)

右上の密度を増やし、160×160格子のうち36セルを別の順序で最後に投入します。厳密な質量は 1.550453205372615067… で、角度リスクの全域検算で未解決の箱はゼロです。以前の 1.54509 の構成は補正した平方根時計を全域に用います。[二段階の入力と検証器](docs/paper/triangle-155045/README.md) · [以前の 1.54509 の証明](docs/paper/warped-wavefront/README.md) · [1.517 の証明書](docs/paper/wavefront-1517/README.md) · [Leanの進捗](docs/FORMALIZATION_481.md)

**三つの有限盤で1.522nを超える構成。** 辺長40,037で61,104点、44,453で67,688点、48,149で73,374点の全座標を公開しています。各盤で、互いに点を共有せずどの組み合わせでも適用できる小さな交換だけでも1.522nを超えます。[英語の研究ノート・座標・検証器](docs/research-notes/finite-exchanges/README.md)

以前の715フェーズ版では、60,968件の角度上界から係数 **1.51206** を得ています。対称性を用いて型付きセル242,176個を覆い、そのうち242,172個を採用しました。[再スケーリングの証明](docs/paper/715-corollary/README.md) · [715フェーズ版ZIP](docs/paper/releases/no_three_line_15120_proof_supplement_20261204.zip) · [全件再計算の記録](docs/paper/715-phase/replay_receipt.json)

## 1.501の原稿

[英語PDF](docs/paper/481-phase/output/pdf/no_three_in_line_481_en.pdf)で追補が用いる解析還元定理を示し、481フェーズの構成から `ceil(1.501 * n)` の下界を導いています。[逆ランク205を再現](docs/REPRODUCING.md#reproduce-reverse-rank-205) · [481フェーズ版ZIP](docs/paper/releases/no_three_line_481_complete_en_20261110.zip)

LinuxまたはWSLで検証器をビルドし、逆ランク205の542セルを再計算できます。481フェーズの中で、記録された角度上界が最大のセルを含むフェーズです。

全件再計算では **481フェーズ、正の重みを持つ242,176個の型付きセル**が合格し、受理された481個のCSVが元の記録とバイト単位で一致しました。[論文と検証資料](docs/paper/README.md)から、編集用の原稿、厳密算術チェック、全件再計算手順、実行記録に進めます。

## Lean形式化

各フェーズで各点を使うかどうかが0か1で決まり、フェーズ数と総時間の上限が盤面の大きさによらず固定されている場合を扱っています。盤面のスケジュールが線容量と各点の最終使用時刻でのペア和の上限を満たし、正規化した投入質量が収束すれば、停止で失う点数は期待値で $o(n)$ に収まることをLeanで証明しました。715版のパラメータで投入質量が公開値に収束すれば、十分大きいすべての $n$ で $\lceil 1.51206n\rceil$ 点以上の合法配置が得られます。公開した715フェーズのデータがこれらの仮定を満たすことは、Leanでは未証明です。[条件付き定理](NoThreeLine481/Reduction715.lean) · [正確な仮定と残る作業](docs/FORMALIZATION_481.md#expected-output-for-the-715-phase-parameters)

`target_of_archived481_cell_certificate` は、公開入力の正の重みを持つ各セルで角度上界が成り立つと仮定して、`NoThreeLine.Target` を導きます。スケジュール、質量、線の容量、確率論の部分はLeanで接続済みです。無条件の定理に必要な角度証明書の認証が残っています。[条件付き定理](NoThreeLine481/Archived481.lean) · [形式化の進捗とコンパイル記録](docs/FORMALIZATION_481.md)

監査済み3,242モジュールは初期のLeanスナップショットの範囲です。旧15,348フェーズ構成の進捗は[状態ページ](STATUS.md)、481フェーズ版のコードは[`NoThreeLine481`](NoThreeLine481/)にあります。

## ビルドと参加

Elan、Git、固定されたLeanの依存関係を用意すると、`lake build NoThreeLine.Target NoThreeLine.AffineBranch` で小さなモジュールから確認できます。[Leanのセットアップとビルド手順](docs/REPRODUCING.md#first-lean-build-on-a-new-machine) · [Leanの読み始めに向くモジュール](docs/REPRODUCING.md#lean-reading-paths)

[参加ガイド](CONTRIBUTING.md) · [研究ノート](docs/research-notes/README.md) · [更新履歴](CHANGELOG.md) · [AI使用](AI_USAGE.md) · [MITライセンス](LICENSE)
