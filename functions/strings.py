#shows outputs on uppercase
text="python"
print(text.upper())


#shows outputs as lowercase
text="pranathi"
print(text.lower())


#title of a program
text="python programming"
print(text.title())

#captilising the string
text="pranathi"
print(text.capitalize())


#swap means uppercase converts to lowercase and lowercase conert to uppercase
text="PyThOn"
print(text.swapcase())

#both spaces of a string
text=" hello"
print(text.strip())


#left space of a string
text=" pranathi"
print(text.lstrip())


#right space of a string
text="hello"
print(text.rstrip())

#count of a string
text="banana"
print(text.count("n"))

#replacing the string 
text=" i am pranathi"
print(text.replace("i","I"))  #REPLACE(old,new)

#find the words in a string
text="gopisetti"
print(text.find("p"))

#find the words using index 
text="Gopisetti"
print(text.index("pi"))

text="PyTHoN"
print(text.swapcase().title().capitalize())

#starts with ante string staring lo word unda leda
print("Pranathi".startswith("Pr")) #check chesthadi

print("Pranthi".endswith("hi"))

print("Pranthi".endswith("ly"))

text=" xxX_DATA_Yyyxy  "
print(text.lstrip("xx".strip())) 

text=" xxX_DATA_Yyyxy "
print(text.lstrip()) 
  