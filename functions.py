#function is a reusable block of code

#basic

def greet():
    print("hello")
greet()    
greet()
greet()

#Parameters

def greet(name): #name is a parameter
    print("Hello", name)
    
greet("lekhana")   #lekhana and arjun is an argument(value)
greet("arjun")    

#Multiple parameters

def introduce(name,country):
    print("your name is", name)
    print("you live in", country)

introduce("lekhana","Germany") #orders matters and python assigns argumnets from left to right 

def introduce(name,country):
    print("your name is", name)
    print("you live in", country)
introduce("lekhana","Germany")
introduce("arjun","Germany")

def add(a,b):               #def add(a,b)
   return a + b             #print(a+b)
results = add(2,2)          #add(2,2)
print(results)
    
#print()   =  show it 
#return    =  Give it back      

       