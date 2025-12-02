#Tuple activity2
weather=(1,0,1,0,1,0,0,0,0,1,1,1,1,0,1,0,1,0,1,1,1,0,0,0)
sunny=0
rainy=0
for i in range(0,24):
    if(weather[i]==0):
        rainy=rainy+1
    else:
        sunny=sunny+1
if sunny>rainy:
    print("It's good weather")
else:
    print("It's bad weather")