class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        state = [0] * 101 

        for bulb in bulbs:
            # toggles the bulb at that posn
            state[bulb] ^= 1
        
        result = []
        for i in range(1,101):
            if state[i] == 1:
                result.append(i)
        
        return result 
        

        