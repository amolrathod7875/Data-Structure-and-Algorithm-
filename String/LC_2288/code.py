class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        percent_to_pay = 100 - discount
        words = sentence.split()
        for index, word in enumerate(words):
            if word.startswith("$") and word[1:].isdigit():
                cents = int(word[1:]) * percent_to_pay
                dollars, cents = divmod(cents, 100)
                words[index] = f"${dollars}.{cents:02d}"
        return " ".join(words)
