class Solution:
    def numMusicPlaylists(self, n: int, goal: int, k: int) -> int:
        mod = 10**9 + 7
        cache = {}
        def count(cur_goal, old_songs):
            if cur_goal == 0 and old_songs == n:
                return 1
            if cur_goal == 0:
                return 0
            if (cur_goal, old_songs) in cache:
                return cache[(cur_goal, old_songs)]

            if old_songs < n:
                res = (n - old_songs) * count(cur_goal - 1, old_songs + 1)
            else:
                res = 0
            
            if old_songs > k:
                res += (old_songs - k) * count(cur_goal - 1, old_songs)
            cache[(cur_goal, old_songs)] = res % mod

            return  cache[(cur_goal, old_songs)]
        return count(goal, 0)
            
