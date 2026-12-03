
teploty= [18,22,26,27,21,25,29]
najvysia= teploty[0]
najnisia= teploty[0]
pocet=0
priemerna_teplota=0

def priemer(zoznam):
     sucet=0
     for t in zoznam:
         sucet+= t
         return sucet / len(zoznam)

for t in teploty:
    if t > najvysia:
        najvysia = t         
    if t < najnisia:
     najnisia = t
if t  > 25:
     pocet+=1

     print("Najvysia teplota:", najvysia, "*C")
     print("Najnizsia teplota:",najnisia, "*C")
     print("Pocet dni nad 25*C:" , pocet)
     print("Priemerna teplota:", round(priemerna_teplota,), "*C")



         
