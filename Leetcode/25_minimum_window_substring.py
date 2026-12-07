def sol(s, t):
        min_win = float('inf')
        start = 0
        S = len(s)
        T = len(t)
        if S < T: return ""

        t_freq = {}
        for ch in t:
            if ch in t_freq:
                t_freq[ch] += 1
            else:
                t_freq[ch] = 1
        
        win_len = float('inf')
        win_chars = {}
        left = 0
        start = 0

        def valid():
            for key in t_freq:
                if key not in win_chars: return False
                elif win_chars[key] < t_freq[key] : return False
            return True

        for right in range(S):
            if s[right] in win_chars: win_chars[s[right]] += 1
            else: win_chars[s[right]] = 1

            while valid():
                cur_len = right - left + 1
                if cur_len < win_len:
                    start = left
                    win_len = cur_len
                if win_chars[s[left]] == 1: del win_chars[s[left]] 
                else: win_chars[s[left]] -= 1
                left += 1
        if win_len == float('inf'): return ""
        return s[start : start + win_len]              

s = "ADOBECODEBANC"
t = "ABC"
print(f"Minimum valid window: {sol(s, t)}")

