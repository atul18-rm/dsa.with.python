def distinct_subseq(s):
    mod = 10**9+7
    
    last ={}
    dp=[1]   #dp[i]=counttill i
    for i,ch in enumerate(s,1):
        
        dp.append((dp[-1]*2-dp[last.get(ch,0)])%mod)
        last[ch]=i-1
    return dp[-1]-1%mod
print(distinct_subseq("abcab"))#7
