# 行星行数据（从上到下的顺序）
planetary_rows = {
    "善灵之字": ['א', 'ב', 'ג', 'ד', 'ה', 'ו', 'ז', 'ח', 'ט', 'י', 'כ', 'ל', 'מ', 'נ', 'ס', 'ע', 'פ', 'צ', 'ק', 'ר', 'ש', 'ת'],
    "土星": ['א', 'ח', 'ס', 'ת', 'ז', 'נ', 'ש', 'ו', 'מ', 'ר', 'ה', 'ל', 'ק', 'ד', 'כ', 'צ', 'ג', 'י', 'פ', 'ב', 'ט', 'ע'],
    "木星": ['ב', 'ט', 'ע', 'א', 'ח', 'ס', 'ת', 'ז', 'נ', 'ש', 'ו', 'מ', 'ר', 'ה', 'ל', 'ק', 'ד', 'כ', 'צ', 'ג', 'י', 'פ'],
    "火星": ['ג', 'י', 'פ', 'ב', 'ט', 'ע', 'א', 'ח', 'ס', 'ת', 'ז', 'נ', 'ש', 'ו', 'מ', 'ר', 'ה', 'ל', 'ק', 'ד', 'כ', 'צ'],
    "太阳": ['ד', 'כ', 'צ', 'ג', 'י', 'פ', 'ב', 'ט', 'ע', 'א', 'ח', 'ס', 'ת', 'ז', 'נ', 'ש', 'ו', 'מ', 'ר', 'ה', 'ל', 'ק'],
    "金星": ['ה', 'ל', 'ק', 'ד', 'כ', 'צ', 'ג', 'י', 'פ', 'ב', 'ט', 'ע', 'א', 'ח', 'ס', 'ת', 'ז', 'נ', 'ש', 'ו', 'מ', 'ר'],
    "水星": ['ו', 'מ', 'ר', 'ה', 'ל', 'ק', 'ד', 'כ', 'צ', 'ג', 'י', 'פ', 'ב', 'ט', 'ע', 'א', 'ח', 'ס', 'ת', 'ז', 'נ', 'ש'],
    "月亮": ['ז', 'נ', 'ש', 'ו', 'מ', 'ר', 'ה', 'ל', 'ק', 'ד', 'כ', 'צ', 'ג', 'י', 'פ', 'ב', 'ט', 'ע', 'א', 'ח', 'ס', 'ת']
}

planet_order = ["月亮", "水星", "金星", "太阳", "火星", "木星", "土星"]


def convert_hebrew_name(original_name, suffix_length=2):
    """
    将输入的希伯来名字转换为七个行星领域中的守护天使名字
    """
    prefix = original_name[:-suffix_length] if suffix_length > 0 else original_name
    suffix = original_name[-suffix_length:] if suffix_length > 0 else ""

    results = {}
    spirit_row = planetary_rows["善灵之字"]

    for planet in planet_order:
        converted_prefix = ""
        planet_row = planetary_rows[planet]
        for char in prefix:
            try:
                index = spirit_row.index(char)
                converted_char = planet_row[index]
                converted_prefix += converted_char
            except ValueError:
                converted_prefix += char
        results[planet] = converted_prefix + suffix

    return results
