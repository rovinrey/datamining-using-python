import pandas as pd

data = pd.read_csv('task1.txt', header=None)[0][0]
s = pd.Series(list(data))
nums = s[s.str.isdigit()].astype(int)
nums = nums[nums > 3]

if nums.empty:
    print('none')
else:
    for n in nums:
        print(n)
