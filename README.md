# Kitchen Perfumery: An Inspired-By Black Opium Recipe

[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/tenma325/kitchen-perfumery-black-opium/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/tenma325/kitchen-perfumery-black-opium/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

Bounty: https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135

**Entry:** Black Opium-inspired kitchen perfume (10 g bottle): whisk 6.4 g perfumer's alcohol with 0.5 g black coffee, 0.3 g pear and 0.2 g pink pepper; rest 10 minutes, then stir in 0.6 g jasmine and 0.5 g orange blossom; finish with 0.8 g vanilla, 0.4 g patchouli and 0.3 g cedar. Pour into a dark glass bottle, cap, shake gently, and macerate 3 weeks in a cool dark cupboard, shaking every 2 days, then cure 1 more week before wearing. Patch-test a drop on the inner wrist and wait 24 hours; keep away from eyes, broken skin, flames, children and pets, and never ingest.

## このレシピの考え方

Black Opium について公開されている香りのノートだけを頼りに、
家庭の台所で作れる小さな香水として組み直したレシピです。
市販品の処方そのものではありません。材料はすべてグラムで示し、
遮光瓶1本分の合計がちょうど10グラムになるよう設計しました。
プログラムを実行すると、検証を通過したレシピ文が
`/output/entry.txt` に書き出され、それがそのまま提出文になります。

## 三層の配分について

トップはブラックコーヒー0.5グラム、洋梨0.3グラム、
ピンクペッパー0.2グラムです。コーヒーの苦みを最初に立て、
果実味とスパイスで輪郭を軽くしています。ハートには
ジャスミン0.6グラムとオレンジブロッサム0.5グラムの白い花を置き、
苦い幕開けから重い土台へ唐突に落ちないよう橋渡しさせました。
ベースはバニラ0.8グラム、パチュリ0.4グラム、シダー0.3グラムで、
甘さが最後まで残り、土と木の乾きがそれを引き締めます。
土台の香水用アルコールは6.4グラムで全体の軸になっています。

## なぜこの順番で混ぜるのか

揮発しやすいトップを先にアルコールへなじませ、10分置くことで
コーヒーの苦みが尖らずに広がります。白い花を後から加えるのは、
花の香りがアルコールの刺激に埋もれないようにするためです。
ベースを最後に重ねると、バニラの甘さが全体を包み、パチュリと
シダーが乾いた土台として残る順序が保たれます。

## 手順と熟成

まずアルコールにトップの材料を混ぜて10分休ませ、次に白い花を加え、
最後にベースで仕上げます。遮光瓶に移して冷暗所で3週間寝かせ、
2日ごとに軽く振り、さらに1週間落ち着かせてから使います。
この待ち時間がアルコールの角を取り、層の境目をなめらかにします。

## 安全への配慮

使う前に手首の内側へ1滴置いて24時間様子を見るパッチテストを
必ず行ってください。目や傷のある肌、火気のそばは避け、
子どもやペットの手の届かない場所に保管し、決して飲まないでください。

## 実行方法

```bash
python3 main.py  # /output/entry.txt にエントリーを書き出します
```

プログラムは三層のノートが全て残っていること、グラム合計が
10グラムに一致すること、熟成と安全の記述があること、本文が
1,000文字以内であることを確認してから書き出します。

MIT licensed.
