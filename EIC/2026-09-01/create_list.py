gigabytes = [144,64,32,128]
price = [1200,900,700,1050]
name =  ["John","Lee","Gol","Ximing"]

for j in range(4):

    print(" "*4 + name[j])
    print(f"{'Price':<6}{'GB':>6}")

    for i in range(4):
        
        if j == 0:      
            ok = 800 <= price[i] <= 1000
        elif j == 1:    
            ok = gigabytes[i] > 64 and price[i] < 1100
        elif j == 2:    
            ok = gigabytes[i] >= 128
        else:           
            ok = (price[i] < 1000 and gigabytes[i] > 32) or (price[i] > 1000 and gigabytes[i] > 128)
        print(f"{price[i]:<6}{gigabytes[i]:>6}{'    Consider' if ok else ''}")
    print()
