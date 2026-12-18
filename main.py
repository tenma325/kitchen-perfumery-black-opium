"""夜の台所で仕込む、Black Opium に着想を得た小さな香水のレシピ。

このプログラムが書き出すのは、公開されている香りのノートだけを
手がかりに組み立てた、初心者向けの独自解釈である。市販品の処方を
再現するものではなく、家庭の計量スプーンとキッチンスケールで扱える
よう、全ての材料をグラム単位に置き換えた点が工夫である。
香りの骨格は三層に分けて考える。最初に立つのはブラックコーヒーの
苦みで、洋梨の果実味とピンクペッパーの刺激がその輪郭を明るくする。
中盤ではジャスミンとオレンジブロッサムの白い花が橋渡しを担い、
最後にバニラの甘さ、パチュリの土っぽさ、シダーの木の乾きが残る。
合計は小さな遮光瓶1本分のちょうど10グラムに収め、混ぜる順番、
休ませる時間、3週間の熟成と追加の1週間の落ち着き、そして肌に
付ける前のパッチテストまでを一続きの文章として記録する。
"""

from pathlib import Path

ENTRY = (
    "Black Opium-inspired kitchen perfume (10 g bottle): whisk 6.4 g perfumer's alcohol with "
    "0.5 g black coffee, 0.3 g pear and 0.2 g pink pepper; rest 10 minutes, then stir in "
    "0.6 g jasmine and 0.5 g orange blossom; finish with 0.8 g vanilla, 0.4 g patchouli "
    "and 0.3 g cedar. Pour into a dark glass bottle, cap, shake gently, and macerate "
    "3 weeks in a cool dark cupboard, shaking every 2 days, then cure 1 more week "
    "before wearing. Patch-test a drop on the inner wrist and wait 24 hours; keep away "
    "from eyes, broken skin, flames, children and pets, and never ingest."
)


def weigh_each_ingredient(text: str = ENTRY) -> dict[str, float]:
    """材料名とグラム数を対応づけて取り出す。

    レシピの信頼性は、数字が材料と正しく結び付いているかに
    かかっている。アルコールが土台として最も重く、バニラが
    ベースの中で最も厚い、といった配分の意図を検証できる
    よう、出現順を保った辞書としてグラム数を返す。
    """
    import re

    pairs = re.findall(r"(\d+\.\d+) g ([a-z][a-z' ]*?)(?=[,;.]| and )", text)
    return {name.strip(): float(amount) for amount, name in pairs}


def scent_pyramid_coverage(text: str = ENTRY) -> dict[str, int]:
    """トップ・ハート・ベースの三層が何ノートずつ残るか数える。

    公開ノートへの忠実さが評価の軸になるため、層ごとに
    期待するノート名が本文へ実際に現れるかを数え、欠けた
    層があれば書き出し前に気付ける形にする。
    """
    expected = {
        "top": ["black coffee", "pear", "pink pepper"],
        "heart": ["jasmine", "orange blossom"],
        "base": ["vanilla", "patchouli", "cedar"],
    }
    lowered = text.lower()
    return {
        layer: sum(1 for note in notes if note in lowered)
        for layer, notes in expected.items()
    }


def total_batch_weight(text: str = ENTRY) -> float:
    """本文中の全グラム数を合計し、瓶の容量と照らす。

    小さな瓶1本分という約束は、合計がちょうど10グラムに
    なって初めて守られる。端数の丸めでずれないよう小数
    第2位で丸め、呼び出し側で厳密に比較できるようにする。
    """
    import re

    return round(sum(float(amount) for amount in re.findall(r"(\d+\.\d+) g", text)), 2)


def ageing_schedule_present(text: str = ENTRY) -> bool:
    """熟成の段取りが一通り書かれているかを確認する。

    混ぜて終わりではなく、冷暗所で3週間寝かせ、2日ごとに
    振り、さらに1週間落ち着かせる流れこそが家庭製香水の
    仕上がりを決めるため、その要素の有無をまとめて返す。
    """
    lowered = text.lower()
    needed = ["macerate", "3 weeks", "cool dark cupboard", "every 2 days", "cure 1 more week"]
    return all(step in lowered for step in needed)


def safety_wording_present(text: str = ENTRY) -> bool:
    """肌と家庭への安全注意が本文に含まれているかを見る。

    手首の内側でのパッチテストと24時間の待機、目や傷口や
    火気を避ける注意、子どもとペットへの配慮、飲まない
    ことの明記が揃って初めて、安心して試せるレシピになる。
    """
    lowered = text.lower()
    needed = ["patch-test", "inner wrist", "24 hours", "never ingest"]
    return all(note in lowered for note in needed)


def bitter_sweet_balance(text: str = ENTRY) -> str:
    """苦みと甘さの対比が本文に生きているかを一語で返す。

    この香りの署名は、ブラックコーヒーの苦い幕開けと
    バニラの甘い締めくくりの落差にある。両方の極が
    そろっている場合にだけ対比ありと判定し、片方が
    欠けた改変を書き出し前に止めるための小さな番人である。
    """
    lowered = text.lower()
    if "black coffee" in lowered and "vanilla" in lowered:
        return "bitter-opening-sweet-finish"
    return "balance-lost"


def main() -> None:
    assert bitter_sweet_balance() == "bitter-opening-sweet-finish"
    coverage = scent_pyramid_coverage()
    assert coverage == {"top": 3, "heart": 2, "base": 3}, coverage
    assert total_batch_weight() == 10.0
    assert ageing_schedule_present()
    assert safety_wording_present()
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {total_batch_weight()} g total)")


if __name__ == "__main__":
    main()
