from planetary_converter import convert_hebrew_name
from hebrew_shifter import HebrewLetterShifter


def generate_ritual(original_name, suffix_length=2, ruling_planet=None, power_names=None):
    """
    生成完整的仪式流程文本
    """
    planetary_names = convert_hebrew_name(original_name, suffix_length)

    if ruling_planet is None:
        ruling_planet = "月亮"

    ruling_planet_name = planetary_names.get(ruling_planet, "")

    ritual_text = f"""
首先，面向东方，执行这个仪式。

"那不可理解的神，那头戴面纱的神；那施行公义的神，那永恒不灭的神。他的名字是
应当被称颂的，正因他是七大天堂的王，而在他的宫殿与大地之间，是闪烁着的伟大造物们。"

"我召唤你，伟大的，纯洁的灵体啊，我奉那口衔公义之剑者，赐人智慧者召唤你。在月
亮间，我召唤你【{planetary_names["月亮"]}】；在水星间，我召唤你【{planetary_names["水星"]}】；在金星间，我召唤你【{planetary_names["金星"]}】；
在太阳间，我召唤你【{planetary_names["太阳"]}】；在火星间，我召唤你【{planetary_names["火星"]}】；在木星间，
我召唤你【{planetary_names["木星"]}】；在土星间，我召唤你【{planetary_names["土星"]}】。我用七种方言召唤你的名字，并
召唤你的根本之名 {original_name}，提升我的灵魂，令我的思想与精神向上，令我能够感知到神
圣的天使的存在。"

"听啊，{original_name}，我呼唤你强大的诸名！"

在这段话之后，接入我们先前谈论的，有关守护天使的二十二种写法的力量之名。
"""

    if power_names and len(power_names) >= 22:
        shifter = HebrewLetterShifter()
        ritual_text += "\n二十二种力量之名：\n"
        for i, name in enumerate(power_names[:22], 1):
            latin = shifter.transliterate(name) if name else ""
            ritual_text += f"{i}. {name}（近似读音: {latin}）\n"
    elif power_names:
        shifter = HebrewLetterShifter()
        ritual_text += "\n力量之名：\n"
        for i, name in enumerate(power_names, 1):
            latin = shifter.transliterate(name) if name else ""
            ritual_text += f"{i}. {name}（近似读音: {latin}）\n"
    else:
        ritual_text += "\n（此处应插入22个力量之名）\n"

    ritual_text += f"""
现在，在力量之名念诵完毕后，向东方展示你的戒指，并如此宣言：
Aneh Li Malach {original_name}！（回应我的呼唤，{original_name}！）【X3】
（注：X3 的意思是重复三次）

你是 Qadosh（向东画一个十字），Elohi（向南画一个十字），Ha-Malachim（向西画一个十字）。

你是星星自身，是我在地上的记录者，在（{ruling_planet}）的领域中，你被称作（{ruling_planet_name}）（向北画一个十字）。

你即是我，{original_name}。

前来吧，今晚就立刻前来。令我们之间的约显现，属灵的天使啊。

我以知性的人的名义向你们宣告，我以刻在天堂大门上的名字向你们宣告，我以先知们陈述
的话语向你们宣告。

Dahaviel【X7】Qashriel【X7】Gahuriel【X7】Zakutiel【X7】Tophchiel
【X7】Dahariel【X7】Matqiel【X7】Shauiel【X7】，来吧，你们这些侍奉在 Hechal 前的天使
们，凭你们立的约把门打开吧。愿神的祝福临到你们的头上，使你们接近更高的天堂。Amen。
"""

    return ritual_text
