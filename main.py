p = [800,1000,3500,200,4300,920,2000]
pr = 0
for i in range(1,len(p)):
    if p[i] > p[i - 1]:
        pr += p[i] - p[i - 1]
print("Prices:",p)
print("Profit:",pr)
#PART - 2 Left Tallest Bar
h = [0,1,1,1,0,0,0,0,2,2,2,2,2,3,3,3,0,0,0,3,0,2,2,1,1,1,3,2,1,1,0]
n = len(h)
lt =  [0] * n
lt[0] = h[0]
for i in range(1,n):
    lt[i] = max(lt[i - 1], h[i])
#PART - 3 Right Tallest Bar
print("Original list:",h)
print("Left tallest: ",lt)

rt = [0] * n
rt[n - 1] = h[n - 1]
for i in range(n -2,-1,-1):
    rt[i] = max(rt[i + 1], h[i])

print("Right tallest: ",rt)
#PART - 4 Water Trapped
w = 0
for i in range(n):
    w += min(lt[i],rt[i]) - h[i]
print("Water:",w)