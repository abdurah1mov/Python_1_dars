pul = int(input("Pulni kiriting -> "))

pul50 = pul // 50000
pul10 = (pul % 50000) // 10000
pul1 = (pul % 50000) % 10000 // 1000

print(f"50 000 so'mlik kupyura : {pul50}ta\n10 000 so'mlik kupyura : {pul10}ta\n 1 000 so'mlik kupyura : {pul1}ta")