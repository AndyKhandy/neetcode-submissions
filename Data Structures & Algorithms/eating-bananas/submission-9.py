class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # number of bananas in hte ith pile = piles[i]
        # h = # of hours to eat all bananas

        # k = bananas/hour 
        # if pile < k bananas you may finish eating the pile but cannot eat from another pile
        # so if time is 0.5 we have to do 1 math.ceil

        # want the smallest k possible
        l,r = 1, max(piles) # r is the max limit for our k 
        k = r # we can confirm that r bananas/hour would fit the time limit


        while l <= r:
            m = (l+r) // 2
            # m would be our k candidate
            time_used = 0
            for pile in piles:
                time_taken = math.ceil(pile/m)
                # if our pile had 5 bananas and our rate was 3 bananas it would take 1.66 but we round to 2 
                time_used+=time_taken
            
            if time_used <= h:
                k = m
                r = m - 1
            else:
                # time_used > h meaning we need a higher mid value for bananas/hour
                l = m + 1
        
        return k
            