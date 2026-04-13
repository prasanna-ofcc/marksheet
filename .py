
import pandas as pd
import numpy as np
rolno=list(range(1001,1016))
marks=np.random.randint(20,101,(15,5))
sub=["Eng","Mat","Phy","Che","Bio"]
names = [
    "Prasanna","Arun","Luffy","Naruto","Gokul","Eren","Karthik","Levi","Sasuke","Deepak","Itachi","Manoj","Zoro","Naveen","Tanjiro"]
df=pd.DataFrame(marks,columns=sub,index=rolno)
#print total
df["Tot"]=df["Eng"]+df["Mat"]+df["Phy"]+df["Che"]+df["Bio"]
df["Name"]=names
def grade(n):
     if n>90:
         return "A"
     elif n>80 and n<=90:
         return "B"
     elif n>70 and n<=80:
         return "C"
     elif n>60 and n<=70:
         return "D"
     elif n>45 and n<=60:
         return "E"
     else:
         return "U"

for i in rolno:
    l=[]
    for s in sub:
        mark=df.loc[i,s]
        if mark>=35:
            l.append(1)
    if sum(l)==5:
        df.loc[i,"Status"]="Pass"
    else:
        df.loc[i,"Status"]="Fail"  
print(df)
sdf=pd.DataFrame()
for i in rolno:
    print("-"*80)
    print(" "*25,"MARKSHEET")
    print(" "*20,"Sri Vignesh Vidyalaya")
    
    print()
    print()
    print('Roll no:',i,end='')
    print(" "*30,"Name:",df.loc[i,"Name"])
    print()
    sdf["Subject"]=sub
    n=0
    for s in sub:
        mark=df.loc[i,s]
        sdf.loc[n,"Mark"]=mark
        sdf.loc[n,"Grade"]=grade(mark)
        n+=1
    print(sdf)
    print()
    print("Total:",df.loc[i,"Tot"]," "*32,"Result:",df.loc[i,"Status"])
    
