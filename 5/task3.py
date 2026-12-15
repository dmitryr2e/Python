word = input().strip()
n = int(input())

words = {}
for i in range(n):
    k = input().strip()
    v = input().strip()
    words[k] = v

for i in range(1, len(word)):
    left = word[:i]
    right = word[i:]
    if left in words and right in words:
        print(words[left] + words[right])
        break
