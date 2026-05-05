# Boucle for #2

# NE PAS TOUCHER
symbol = 'X'
repeat = 5
# NE PAS TOUCHER

for i in range(8) :
    for j in range(i + 1):
        aff+=symbol
    if i < repeat - 1:
        aff += "-"
print (aff)
