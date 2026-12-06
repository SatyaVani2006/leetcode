class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        sorted_score = sorted(score, reverse=True)

        d = {}

        for i in range(len(sorted_score)):
            if i == 0:
                d[sorted_score[i]] = "Gold Medal"

            elif i == 1:
                d[sorted_score[i]] = "Silver Medal"

            elif i == 2:
                d[sorted_score[i]] = "Bronze Medal"

            else:
                d[sorted_score[i]] = str(i + 1)

        result = []

        for i in score:
            result.append(d[i])

        return result
        