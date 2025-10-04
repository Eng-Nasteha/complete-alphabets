magac = input("Magacaga geli: ")

xaraf_count = {}
for xaraf in magac:
    if xaraf in xaraf_count:
        xaraf_count[xaraf] += 1
    else:
        xaraf_count[xaraf] = 1

for xaraf, tir in xaraf_count.items():
    print(f"Xarafka '{xaraf}' wuxuu soo noqday {tir} jeer.")
