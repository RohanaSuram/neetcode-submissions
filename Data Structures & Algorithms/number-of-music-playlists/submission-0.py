class Solution:
    def numMusicPlaylists(self, n: int, goal: int, k: int) -> int:
        mod = 10**9 + 7
        chache = {}

        def count(cur_goal, old_songs):
            if cur_goal == 0 and old_songs == n:
                return 1
            if cur_goal == 0 or old_songs > n:
                return 0
            if (cur_goal, old_songs) in chache:
                return chache[(cur_goal, old_songs)]

            #choose new songs
            if old_songs < n:
                res = (n - old_songs) * count(cur_goal - 1, old_songs + 1)
            else:
                res = 0
            #choose old song
            if old_songs > k:
                res += (old_songs - k) * count(cur_goal - 1, old_songs)
            chache[(cur_goal, old_songs)] = res % mod
            return chache[(cur_goal, old_songs)]
        
        return count(goal, 0)
