import random
secret_number = random.randint(1, 100)
attempt = 0
max_attempt = 10
print("\n1. play\n2. see_rule\n3. exit")
choice = input("1/2/3")
if choice == "3":
   print("goodbye")
elif choice == "2":
     print("guess secret number , you have maximum 10 atempt. every wrong guess cut a attempt.")
if choice == "1":
   while True:
         guess_number = int(input("guess number bro"))
         if guess_number == secret_number:
            print(f"how is this possible bro!!. you win in {attempt}")
            attempt = attempt + 1
            print(f"attempt={attempt}")
            break
         elif guess_number > secret_number:
              attempt = attempt + 1
              print("thoda kam karo vai")
              print(f"attempt = {attempt}")
         elif guess_number < secret_number:
              print("bada socho vai")
              attempt = attempt + 1
              print(f"attempt = {attempt}")
         if attempt >= max_attempt:
            print(f"attempt = {attempt}")
            print(f"{secret_number}tumse na ho payega")
            break
else:
    print("some thing error")

