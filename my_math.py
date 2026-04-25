import sys
import os 

Etext = ("bad request. please try again with a new input")

loading = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]


#functions

def abs(x):                 #absaloute value function, returns the absaloute value
                            #status = working 
    try:
        x = float(x)
        if x == 0:  return x
        elif x < 0: return x*-1
        else:       return x
    except:
        print(Etext)
        return False

def pow(x,y):               #power function. takes value X to power Y and returns 
                            #status = working
    try:
        x,y =       float(x),float(y)
        return      x**y
    except:
        print(Etext) 
        return  False

def sqrt(x):                #square root function, gives square root of vale X in return format
                            #status = working
    try:
        x= float(x)
        if x < 0: x = x*-1
        y = 0
        l = 0
        o = 0
        while x - (y*y) > 0.001:
            y = y + 0.01
            if l == 10: l = 0
            if o == 1000000:
                sys.stdout.write(f"\rthinking {loading[l]} :  ")
                o = 0
                l = l + 1
            else: o = o + 1
        return round(y,2)
    except:
        print(Etext)
        return False

def floor(x: float):        # floor function, returns largest integer <= x
    try:
        if x == 0: return 0
        elif x > 0:
            return int(x)
        else:
            y = int(x)
            return y if x == y else y - 1
    except:
        print(Etext)
        return False
    

def is_prime(x: float):
    try:
        if x % 1 != 0: return False  # reject decimals
        x = int(x)
        if x < 2: return False
        for i in range(2, x):
            if x % i == 0: return False
        return True
    except:
        print(Etext)
        return False

#output/main function for testing 

# #floor testing code

# answer = floor(input("welcome user. please enter a number to find the floor of. \n\tEnter num: "))
# if answer == False: 
#     while True:
#         answer = floor("try again") 
#         if answer == False: pass
#         else:
#             print(answer)
#             break
# else: print(answer)

# #sqrt testing code
# '''
# answer = sqrt(input("welcome user. please enter a number to find the square root of. \n\tEnter num: "))
# if answer == False: 
#     while True:
#         answer = sqrt("try again") 
#         if answer == False: pass
#         else:
#             print(answer)
#             break
# else: print(answer)
# '''