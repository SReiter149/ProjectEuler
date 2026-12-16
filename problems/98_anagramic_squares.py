"""
PROBLEM
ANSWER: 18769
COMPLEXITY:
"""
from useful_functions import test
import itertools

def compute(WORDS):
	anagrams = {}
	for word in WORDS:
		key = "".join(sorted(word))
		if key not in anagrams:
			anagrams[key] = []
		anagrams[key].append(word)
	
	ans = 0
	for (key, words) in anagrams.items():
		for i in range(len(words)):
			for j in range(i + 1, len(words)):
				assignments = {}
				ans = max(max_square_pair(words[i], words[j], 0, assignments, [False] * 10), ans)
	return str(ans)

def is_square(num):
    return int(num**0.5)**2 == num

# Strings a and b must be anagrams of each other.
def max_square_pair(a, b, index, assignments, isdigitused):
	if index == len(a):
		if      a[0] in assignments and assignments[a[0]] == 0 or \
		        b[0] in assignments and assignments[b[0]] == 0:
			return 0
		
		anum = 0
		bnum = 0
		for (x, y) in zip(a, b):
			anum = anum * 10 + assignments[x]
			bnum = bnum * 10 + assignments[y]
		if is_square(anum) and is_square(bnum):
			return max(anum, bnum)
		else:
			return 0
	
	elif a[index] in assignments:
		return max_square_pair(a, b, index + 1, assignments, isdigitused)
	
	else:
		result = 0
		for i in range(10):
			if not isdigitused[i]:
				isdigitused[i] = True
				assignments[a[index]] = i
				result = max(max_square_pair(a, b, index + 1, assignments, isdigitused), result)
				del assignments[a[index]]
				isdigitused[i] = False
		return result


def brute_force(file = "files/p098_words.txt"):
    f = open(file)
    WORDS = f.read().replace('"', '').split(',')
    return compute(WORDS)

def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force,1)
    print()
    test(eligant_solution,1)

"""
NOTES: 
problem seemed annoying and boring, stole code from here: 
https://github.com/nayuki/Project-Euler-solutions/blob/master/python/p098.py?ts=4
"""