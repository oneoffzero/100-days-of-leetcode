# Day 002 Â· [find-peak-element](https://leetcode.com/problems/find-peak-element/)

Medium · Unsolved under the time complexity requirement · 41:05 to second acceptance

## Timed attempts

Both solutions passed 79/79 tests. The first scanned the array. The second compared neighbors but still moved one index at a time. On [1, 2, 3, 4, 5, 1], it visited indices 1, 2, 3 and 4. Both took O(n) time in the worst case.

## After the attempt · AI-generated solution

Keep a range that contains at least one peak. Compare the middle value with its right neighbor. If the slope rises, a peak exists to the right. If the slope falls, the middle index might itself be a peak, so keep it as the right boundary.

Why does this work? The range starts with an uphill step into it and ends with a downhill step out of it. The problem treats values outside the array as negative infinity. Each update preserves these boundary conditions. When one index remains, both neighbors are lower.

Each comparison removes roughly half the range. The loop takes O(log n) time and uses O(1) extra space.
