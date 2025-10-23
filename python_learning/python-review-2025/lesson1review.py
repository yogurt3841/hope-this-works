#Part one: For each line of code below, write what type of variable is being stored (string, integer, or float). Write your answer as a comment next to each line of code.

first_name = "Bro" # for example: this is a string
food = "pizza" #string
email = "Bro123@fake.com" #string
age = 25 #integer
quantity = 3 #integer
price = 10.99 #float
gpa = 3.2 #float
distance = 5.5 #float

#Part 2 – Predict the Output

#Without running the code, predict what each line will print:
print(f"Hello {first_name}") # for example: Hello Bro
print(f"You like {food}") # for example: You like pizza
print(f"Your email is: {email}") # your email will be Bro123@fake.com
print(f"You are {age} years old") #your age will be 25
print(f"You are buying {quantity} items") #your quantity will be 3
print(f"The price is ${price}") #your price will be 10.99
print(f"Your GPA is {gpa}") # Your gpa will be 3.2
print(f"You ran {distance} km") #Your distance will be 5.5


# Part 3 – Fix the Errors

# The following code has two mistakes.
# Find and fix them so it runs correctly.

name = "Bro"
food = "pizza"
print("Hello:", name )
print("You like:", {food})

# Missing quotes and wrong variable name
food = "pizza"
print(f"You like", {food})

# Wrong f-string format
age = 17
print(f"You are {age} years old")

# Mismatched parentheses
price = 12.99
print(f"The total price is $:" + {price})
      

# Variable name spelled incorrectly
name = "Bro"
print("Bro " + {name})

# Using + instead of commas
name = "Bro"
print("Hello " , {name})

# Mixing single and double quotes incorrectly
email = "Bro123@fake.com"
print(f"Your email is:, {email}")

# Forgot to include the f before the string
age = 21
print(f"You are {age} years old")

# Trying to use a number as a variable
cool = "yes"
print(f"Am I cool?:" + {cool})
#rule: variables names cannot start with a number
# another rule is no spaces in variables names
# example my variable= 5 #correct
#correct: my_variable= 5"
#correct: myVariable = 5
# another rule is no special characters except _
# example: my-variable= 5 #incorrect
#correct: my-variable= 5
#incorrect: my$variable= 5 #incorrect
#correct:my_variable=5
# no reserved keywords like class,def, return, etc.

# Missing curly braces
quantity = 3
print(f"You are buying {quantity} items")

# Using a reserved keyword
clase= "ECS"
print("You are in:", {clase})



# Part 4 – Create Your Own

# Write a short Python program that:
weather= "summer"
heat=76 
day= "monday" 
print(f" It's finally that time of the year! It's {weather}, and it's already {heat} degrees and it's only {day}")
# Creates at least three variables (a string, an integer, and a float)

# Prints a formatted message using f-strings that combines all three.
#  Example:
movie = "Inception"
rating = 9.5
year = 2010
print(f"My favorite movie is {movie}, released in {year}, rated {rating}/10!")