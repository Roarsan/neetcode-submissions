class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        output = len(temperatures) * [0]


        for i,temp in enumerate(temperatures):
            while stack and stack[-1][0] < temp:
                stk_t,stk_i = stack.pop()
                output[stk_i] = i - stk_i

            stack.append((temp,i))
        return output



