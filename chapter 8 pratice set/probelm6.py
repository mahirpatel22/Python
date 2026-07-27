# 6. Write a python function which converts inches to cms.
def inches_to_cms(n):
    ans= n*2.55
    return ans

n=int(input(" enter a value in inches:"))
b=inches_to_cms(n)
print(b)