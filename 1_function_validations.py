from pydantic import validate_call, StrictInt, PositiveInt

@validate_call
def add_number(a:PositiveInt, b:StrictInt): #stop auto conversetion strick conversion
    return a + b

a = add_number(0,4) #auto convert in int and pass inside the functions
print(a)


# positive int 
