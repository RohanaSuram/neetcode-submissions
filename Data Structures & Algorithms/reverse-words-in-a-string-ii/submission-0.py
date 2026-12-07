class Solution:
    def reverseWords(self, s: List[str]) -> None:
        n = len(s)

        # Reverse the entire array
        for i in range(n // 2):
            temp = s[i]
            s[i] = s[n - i - 1]
            s[n - i - 1] = temp

        i = 0
        lastind = 0

        while i < n:

            # Find the last index of the current word
            while lastind + 1 < n and s[lastind + 1] != " ":
                lastind += 1

            # Calculate the length of the word
            length = lastind - i + 1

            # Reverse the current word
            for j in range(i, i + length // 2):
                temp = s[j]
                s[j] = s[lastind - (j - i)]
                s[lastind - (j - i)] = temp

            # Skip the space and move to the next word
            i = lastind + 2
            lastind = i