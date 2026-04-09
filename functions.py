from functools import reduce

print("---- Functions ----")

print("Reduce:", reduce(lambda x,y: x+y, [1,2,3]))

text = " hello "
print("Strip:", text.strip())

print("Enumerate:")
for i, val in enumerate(['a','b']):
    print(i, val)

print("Round:", round(3.456,2))

print("Max:", max([1,2,3]))
print("Min:", min([1,2,3]))

print("Map:", list(map(lambda x: x*2, [1,2,3])))

print("Sorted:", sorted([3,1,2]))