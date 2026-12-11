class Solution:

  def canMakeSubsequence(self, s: str, t: str) -> bool:
    n, m = len(s), len(t)
    if n > m:
      return False

    # earliest[i]: smallest index in t after matching s[0..i-1] greedily
    earliest = [m + 1] * n
    j = 0
    for i in range(n):
      earliest[i] = j
      while j < m and t[j] != s[i]:
        j += 1
      if j == m:
        # s[i] itself couldn't be matched, so subsequent earliest[k] (k > i) are impossible
        for k in range(i + 1, n):
          earliest[k] = m + 1
        break
      j += 1

    # If all characters of s were matched in order, s is already a subsequence of t
    if j <= m and all(
        earliest[i] < m or (i == n - 1 and j <= m) for i in range(n)
    ):
      # Check if s is already a subsequence cleanly via two pointers
      p = q = 0
      while p < n and q < m:
        if s[p] == t[q]:
          p += 1
        q += 1
      if p == n:
        return True

    # latest[i]: largest starting index in t for matching s[i+1..n-1] greedily from the right
    latest = [-1] * n
    j = m - 1
    for i in range(n - 1, -1, -1):
      latest[i] = j
      while j >= 0 and t[j] != s[i]:
        j -= 1
      if j < 0:
        for k in range(i - 1, -1, -1):
          latest[k] = -1
        break
      j -= 1

    for i in range(n):
      if earliest[i] <= latest[i]:
        return True

    return False 
