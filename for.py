for toq in range(1,21,2):
    print(f"Toq sonlar: {toq}")

qoshish=0
for son  in range(1,6) :
    son=int(input(f"{son}-sonni kiriting: "))
qoshish=qoshish+son
print("yigindi",qoshish)

for harf in "Lorem ipsum dolor, sit amet consectetur adipisicing elit. Cumque, sed perspiciatis. Culpa autem incidunt possimus molestiae tempore" :
    if harf.lower() in "a,e,u,i,o" :
        print(harf)

n = int(input("Son kiriting: "))
faktorial = 1

for f in range(1, son1 + 1):
    faktorial *= f

print(f"{n}! = {faktorial}")

royxat=[12,-48,85,13,-74,-1,15,-6-5,4,45,74]
for x in royxat :
     if x>0 :
        print("Musbat sonlar:", x)