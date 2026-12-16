class Solution:
    def maxProduct(self, words: list[str]) -> int:
        max_product = 0
        for i in range(len(words)):
            for j in range(i + 1, len(words)):
                common = False

                for ch in words[i]:
                    if ch in words[j]:
                        common = True
                        break

                if common == False:
                    product = len(words[i]) * len(words[j])

                    if product > max_product:
                        max_product = product

        return max_product
