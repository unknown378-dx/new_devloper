print("===calculator===")
while True:
      print("\n1. add\n2. subtract\n3. multiply\n4. divide\n5. exit")
      choice = input("1/2/3/4/5")
      if choice == "1":
         first_no = int(input("enter digit"))
         second_no = int(input("second digit"))
         calculate = first_no + second_no
         print(f"calculate = {calculate}")
      elif choice == "2":
          first_no = int(input("enter digit"))
          second_no = int(input("second digit"))
          calculate = first_no - second_no
          print(f"calculate = {calculate}")
      elif choice == "3":
           first_no = int(input("enter digit"))
           second_no = int(input("second digit"))
           calculate = first_no * second_no
           print(f"calculate = {calculate}")
      elif choice == "4":
           first_no = int(input("enter digit"))
           second_no = int(input("second digit"))
           calculate = first_no /  second_no
           print(f"calculate = {calculate}")
      elif choice == "5":
           break

      else:
         print("some thing error")
