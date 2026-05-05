# Utilisation d'une fonction

# NE PAS TOUCHER
values = [31, 41, 97, 10, 75, 22, 51, 61, 56, 21, 23, 99, 55, 64, 72, 49, 14, 68, 13, 59, 94, 93, 26, 25, 54, 63, 99, 42, 88]
# NE PAS TOUCHER

liste = []
for items in  values:
    if items % 3 == 0:
        liste.append(items)
        
resultat = '-'.join(map(str,liste))
print (resultat)
