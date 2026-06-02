# -*- coding: utf-8 -*-
"""
Created on Thu Sep  5 08:44:02 2024

@author: Admin
"""
print("------*---------*-----------*------------------*-------------*-----------")
print("                                    Hotel taj")
print("------*---------*-----------*-----------------*--------------*-----------")
print("\n")
print("*************************************************************************")
print( "                                   Hotel menu")
print("*************************************************************************")
print("\n")
print("---------------------------BEVARAGES------------------------------------)           ")
print(" 1  Regular Tea............. 20.00")
print(" 2  Masala Tea.............. 25.00")
print(" 3  Coffee.................. 25.00 ")
print(" 4  Cold Drink.............. 25.00 ")
print(" 5  Bread Butter............ 30.00 ")
print(" 6  Bread Jam............... 30.00")
print(" 7  Veg. Sandwich........... 50.00 ")
print(" 8  Veg. Toast Sandwich..... 50.00  ")
print(" 9  Cheese Toast Sandwich... 70.00")
print(" 10 Grilled Sandwich........ 70.00 ")
print("************************************************************************")
print("\n")
print("---------------------------SOUPS--------------------------------------")
print(" 11 Tomato Soup............ 110.00")
print(" 12 Hot & Sour............. 110.00  ")
print(" 13 Veg. Noodle Soup....... 110.00")
print(" 14 Sweet Corn............. 110.00   ")
print(" 15 Veg. Munchow........... 110.00 ")
print("************************************************************************")
print(" \n")
print("-------------------------MAIN COURSE------------------------------------")
print(" 16 Shahi Paneer........... 110.00   ")
print(" 17 Kadai Paneer........... 110.00   ")
print(" 18 Handi Paneer........... 120.00 ")
print(" 19 Palak Paneer........... 120.00")
print(" 20 Chilli Paneer.......... 140.00")
print(" 21 Matar Mushroom......... 140.00  ")
print(" 22 Mix Veg................ 140.00")
print(" 23 Jeera Aloo............. 140.00  ")
print(" 24 Malai Kofta............ 140.00 ")
print(" 25 Aloo Matar............. 140.00  ")
print(" 26 Dal Fry................ 140.00")
print("27 Dal Makhani............ 150.00")
print("28 Dal Tadka.............. 150.00")
print("*************************************************************************")
print("\n")
print("--------------------------ROTI-------------------------------------------")
print(" 29 Plain Roti.............. 15.00")
print(" 30 Butter Roti............. 15.00")
print(" 31 Tandoori Roti........... 20.00")
print(" 32 Butter Naan............. 20.00")
print("**************************************************************************")
print("\n")
print("------------------------RICE----------------------------------------------")
print(" 33 Plain Rice.............. 90.00")
print(" 34 Jeera Rice.............. 90.00")
print(" 35 Veg Pulao.............. 110.00")
print(" 36 Peas Pulao............. 110.00")
print("**************************************************************************")
print("\n")
print("------------------------- SOUTH INDIAN------------------------------------")
print(" 37 Plain Dosa............. 100.00")
print(" 38 Onion Dosa............. 110.00")
print(" 39 Masala Dosa............ 130.00")
print(" 40 Paneer Dosa............ 130.00")
print(" 41 Rice Idli.............. 130.00")
print(" 42 Sambhar Vada........... 140.00")
print("**************************************************************************")
print("\n")
print("----------------------ICE CREAM-------------------------------------------")
print(" 43 Vanilla................. 60.00")
print(" 44 Strawberry.............. 60.00")
print(" 45 Pineapple............... 60.00")
print(" 46 Butter Scotch........... 60.00")
print("***************************************************************************")
print("\n")
print("Press 0 to 46 enter chioce=0 for bill")
r=0
while (True):
                ch=int(input("enter the value for choice="))
                if ch == 1 or ch == 31 or ch == 32:
                    rs = 20
                    r = r+rs
                elif ch<=4 and ch>=2:
                    rs=25
                    r=r+rs
                elif ch<=6 and ch>=5:
                    rs=30
                    r=r+rs
                elif ch<=8 and ch>=7:
                    rs=50
                    r=r+rs
                elif ch<=10 and ch>=9:
                    rs=70
                    r=r+rs
                elif (ch<=17 and ch>=11) or ch==35 or ch==36 or ch==38:
                    rs=110
                    r=r+rs
                elif ch<=19 and ch>=18:
                    rs=120
                    r=r+rs
                elif (ch<=26 and ch>=20) or ch==42:
                    rs=140
                    r=r+rs
                elif ch<=28 and ch>=27:
                    rs=150
                    r=r+rs
                elif ch<=30 and ch>=29:
                    rs=15
                    r=r+rs
                elif ch==33 or ch==34:
                    rs=90
                    r=r+rs
                elif ch==37:
                    rs=100
                    r=r+rs
                elif ch<=41 and ch>=39:
                    rs=130
                    r=r+rs
                elif ch<=46 and ch>=43:
                    rs=60
                    r=r+rs
                elif ch==0:
                    break
                else:
                    print("================================")
                    print("!!..Wrong Choice..!!")
                    print("=================================")
print("---------------------------------------")
print("Total Bill: ",r)
print("---------------------------------------")