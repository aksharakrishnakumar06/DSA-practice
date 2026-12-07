class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        last_bucket = -2  # Store index of last placed bucket

        for i in range(n):
            if hamsters[i] == 'H':
                # Check if hamster is already fed by the bucket placed at i - 1
                if last_bucket == i - 1:
                    continue
                
                # Prefer placing a bucket on the right (i + 1) to cover future hamsters
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    last_bucket = i + 1
                # Fallback to placing a bucket on the left (i - 1)
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    last_bucket = i - 1
                else:
                    return -1

        return buckets
