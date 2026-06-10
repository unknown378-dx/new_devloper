phone_dictonary = {}
print("\n1.add number\n2.remove number\n3. search number\4.exit")
while True:
      choice = input("1/2/3/4")
      if choice == "4":
         print("goodbye")
         break
      elif choice == "1":
           naam = input("name of contact")
           number = int(input("number"))
           phone_dictonary[naam] = number
           print(f"{naam} ka contact save hua")
      elif choice == "2":
           naam = input("kiska contact delete karna hai")
           if naam in phone_dictonary:
              del phone_dictonary[naam]
              print(f"{naam} ka contact delete hua")
           else:
              print(f"{naam}number not found")
      elif choice == "3":
           naam = input("enter contact naam")
           if naam in phone_dictonary:
              print(f"{phone_dictonary[naam]}")
           else:
               print(" contact not found")
      else:
          print("some thing error(retry)")
