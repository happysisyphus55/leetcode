class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        seen = {}
        for word in strs:
            # sort each string alphabetically and check if the anagram is same ? if same append to list , else continue parsing 
            key = ''.join(sorted(word))

            if key not in seen:
                seen[key] = []
            seen[key].append(word)
        
        return list(seen.values())