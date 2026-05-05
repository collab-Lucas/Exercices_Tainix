# Construction de fonctions

# NE PAS TOUCHER
numbers = [28, 79, 94, 57, 36, 20, 12, 2, 31, 85, 56, 66, 26]
# NE PAS TOUCHER

def funccountavg(listnombre):
    sumtotal=0
    for i in range(len(listnombre)) :
        sumtotal+=listnombre[i]
    sumtotal=sumtotal/ len(listnombre)
    return sumtotal

def funccountsupavg(listnombre,average):
    count=0
    for i in listnombre :
        if i > average:
            count+=1
    return count
    
print(funccountsupavg(numbers,funccountavg(numbers) ))
