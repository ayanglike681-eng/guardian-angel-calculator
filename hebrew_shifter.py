class HebrewLetterShifter:
    def __init__(self):
        self.alphabet = [
            'א', 'ב', 'ג', 'ד', 'ה', 'ו', 'ז', 'ח', 'ט', 'י',
            'כ', 'ל', 'מ', 'נ', 'ס', 'ע', 'פ', 'צ', 'ק', 'ר', 'ש', 'ת'
        ]
        self.letter_names = [
            'Aleph', 'Bet', 'Gimel', 'Dalet', 'He', 'Vav', 'Zayin', 'Chet',
            'Tet', 'Yod', 'Kaf', 'Lamed', 'Mem', 'Nun', 'Samekh', 'Ayin',
            'Pe', 'Tsadi', 'Qof', 'Resh', 'Shin', 'Tav'
        ]
        self.letter_values = [
            1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
            20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400
        ]
        self.letter_to_index = {letter: i for i, letter in enumerate(self.alphabet)}

    def shift_letter(self, letter, steps=1, forward=True):
        if letter not in self.letter_to_index:
            return letter
        idx = self.letter_to_index[letter]
        if forward:
            new_idx = (idx - steps) % len(self.alphabet)
        else:
            new_idx = (idx + steps) % len(self.alphabet)
        return self.alphabet[new_idx]

    def shift_text(self, text, steps=1, forward=True):
        result = []
        for char in text:
            result.append(self.shift_letter(char, steps, forward))
        return ''.join(result)

    def generate_sequence(self, seed_text, num_generations=22):
        sequences = []
        current_text = seed_text
        for i in range(num_generations):
            total_value = self.calculate_gematria(current_text)
            sequences.append({
                'generation': i + 1,
                'hebrew': current_text,
                'latin': self.transliterate(current_text),
                'value': total_value,
                'letter_names': [self.get_letter_name(char) for char in current_text]
            })
            current_text = self.shift_text(current_text, forward=True)
        return sequences

    def calculate_gematria(self, text):
        total = 0
        for char in text:
            if char in self.letter_to_index:
                total += self.letter_values[self.letter_to_index[char]]
        return total

    def get_letter_name(self, letter):
        if letter in self.letter_to_index:
            return self.letter_names[self.letter_to_index[letter]]
        return 'Unknown'

    def transliterate(self, text):
        transliteration_map = {
            'א': 'A', 'ב': 'B', 'ג': 'G', 'ד': 'D', 'ה': 'H',
            'ו': 'V', 'ז': 'Z', 'ח': 'Ch', 'ט': 'T', 'י': 'Y',
            'כ': 'K', 'ל': 'L', 'מ': 'M', 'נ': 'N', 'ס': 'S',
            'ע': 'O', 'פ': 'P', 'צ': 'Ts', 'ק': 'Q', 'ר': 'R',
            'ש': 'Sh', 'ת': 'Th'
        }
        result = []
        for char in text:
            if char in transliteration_map:
                result.append(transliteration_map[char])
            else:
                result.append(char)
        return ''.join(result)
