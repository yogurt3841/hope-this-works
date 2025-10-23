#comments in Python start with the '#' 
# The purpose of comments is to explain
# The code and make it more understandable
# Comments are ignored by the Python therpreter
# they are notes for anyone reading the code

# variables are used to store data values
name = "Allyson" # This is a string variable
#string variables are used to store text data.
# noted by the quotation marks around the text.
age = 15     # This is an integer variable
# Integer variables are used to store whole numbers
height = 4,11      # This is a float variable 
# Float variables are used to store decimal numbers
is_student = True # This is a boolean variable
# Now we will print the variables to the console
print("Name:", name)
print("Age:", age)
print("height:", height)
print("is_student:", is_student )

# when we make sentences in python
# we can use the + symbol to join strings together.
#concatenation is the process of joining strings using the + operator.
print("Hello, my name is " + name + ". I am " + str(age) + " years old. ")
# Note: We use the str() function to convert the integer 'age' to a string
# so that we can concatenate it with other strings.
print( " I am " + str(height) + " feet tall ")
# This is the old or classic way of formatting strings in python
# there are never methods like f-strings and the format() method.
print(f" My name is  { name }, I am { age } years old and { height } feet tall.")
date = "2024-06-15"
weather = "sunny"
mood= "happy"
hobby ="painting"
city= "Chicago"
print(f"Today's date is {date}, and the weather today is {weather }, Right now I am {mood}" )

print("we did it!")

      