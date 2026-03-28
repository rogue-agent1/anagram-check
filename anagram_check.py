#!/usr/bin/env python3
"""anagram_check - Check anagrams and find anagram groups."""
import sys, collections

def is_anagram(a, b):
    clean = lambda s: sorted(s.lower().replace(" ", ""))
    return clean(a) == clean(b)

def anagram_key(s): return "".join(sorted(s.lower().replace(" ", "")))

if __name__ == "__main__":
    if len(sys.argv) < 3: print("Usage: anagram_check <word1> <word2>"); sys.exit(1)
    a, b = sys.argv[1], sys.argv[2]
    if is_anagram(a, b): print(f"\"{a}\" and \"{b}\" ARE anagrams")
    else: print(f"\"{a}\" and \"{b}\" are NOT anagrams")
