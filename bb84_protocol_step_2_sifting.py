import random
n=1000000
alice_bits=[]
alice_bases=[]
bob_bases=[]
alice_key=[]
bob_key=[]
bob_result=[]
overall_error=0
sifted_error=0
for i in range(n):
    alice_bits.append(random.randint(0,1))
    alice_bases.append(random.randint(0,1))
    bob_bases.append(random.randint(0,1))
    if alice_bases[i] == bob_bases[i]:
        bob_result.append(alice_bits[i])
        alice_key.append(alice_bits[i])
        bob_key.append(bob_result[i])
    else:
        bob_result.append(random.randint(0,1))
for j in range(n):
    if alice_bits[j] != bob_result[j]:
        overall_error+=1
for k in range(len(alice_key)):
    if alice_key[k] != bob_key[k]:
        sifted_error+=1
print("Overall error rate=", overall_error/n)
print("Sifted error rate=", sifted_error/len(alice_key))