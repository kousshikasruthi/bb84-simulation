#BB84 Protocol Simulation
#Step 1: Matching of Alice's and Bob's bases and bits
#Expected result: Match rate to be around 50% as n grows bigger

import random
n=1000
alice_bits=[]
alice_bases=[]
bob_bases=[]
for i in range(n):
    alice_bits.append(random.randint(0,1))
    alice_bases.append(random.randint(0,1))
    bob_bases.append(random.randint(0,1))
match=0
for i in range(n):
    if alice_bases[i] == bob_bases[i]:
        match+=1
print("Match rate=", match/n)
