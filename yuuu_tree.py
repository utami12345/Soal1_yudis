   
angka = 0
totalgenap = 0
totalganjil = 0
totalinput  = 0

ulang = "y"
while ulang == "y":
    angka = int (input ("masukan angka: "))
    if angka < 0:
        print("angka yang ana. masukan adalah NEGATIF. ")
    else:
        print("angka input positif")
        
    if angka % 2 == 0: 
        print ("angka input adalah genap")
        totalgenap += 1
    else:
        print ("angka input adalah ganjil")
        totalganjil =+ 1
        
    ulang = (input("apakah ingin ulang?"))
    if ulang != "y":
        break
    
total = totalganjil + totalgenap
print(total)
print(totalgenap)
print(totalganjil)