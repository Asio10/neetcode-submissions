class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq=[0]*26
        mapa=defaultdict(list)
        
        for palabra in strs:
            freq=[0]*26
            for letra in palabra:
                freq[ord(letra)-ord('a')]+=1
            
            mapa[tuple(freq)].append(palabra)
        return list(mapa.values())
