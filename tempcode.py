a=int(input("enter the value a: "))
b=int(input("enter the b "))
if a >=b:
      print("true")
else : 

         (false)
##########



first=int(input("enter the value "))

if first % 2 != 0:
             print("this number is odd")


             
##########################


num1=int(input("enter first number :"))
num2=int(input("enter the second number :"))
num3=int(input("enter the third number :"))

if num1>=num2 and num1>=num3:
        print("this is gretest number ",num1)
elif num2>=num1 and num2>=num3:
        print("this is gretest nu ber :",num2)
else:
        print("thisis gretsest number :",num3)

###############

num=int(input("enter the number :"))

if num % 7 ==0:
        print(num,"the number is multipler of 7. ")
else:
  print(num,"the number is non multiler of 7.")

  #####################
  favorite_movie = []
  for i  in range (3):
          movie=input("enter the movie name {i+1} : ")
          favorite_movie.append(movie)
          print("favorite movie are :",favorite_movie)
##########


list1 = [1, 2, 3, 4, 5, 6]
list2 = [1, "abc", "abc", 1]
list3 = [1, 2, 3]

# Function to check if a list is a palindrome
def is_palindrome(lst):
    original = lst.copy()
    reversed_list = lst[::-1]
    return original == reversed_list

# Loop through the lists and check each one
for lst in [list1, list2, list3]:
    print(f"List: {lst}")
    if is_palindrome(lst):
        print("Result: It's a palindrome.\n")
    else:
        print("Result: It's NOT a palindrome.\n")
######################
word_meaning ={
    "table":["a piece of furniture","list of facts and figurs"],
    "cat":["a samll animal"]
    }
print(word_meaning)
#################
subject=["python","java","c++","python","javascript","java","python","java","c++","c"
         ]
unique_subject=set(subject)
classrooms_needed = len(unique_subject)
print("number of classroom needed:",classrooms_needed)
#################
i=100

while i>=1:
    print(i)
    i -= 1 

    #######333
    n= int(input("enter a number :"))
    i = 1 
    while i<=10:
        print(f"{n} x {i}= {n*1}")
        i +=1
        ###############