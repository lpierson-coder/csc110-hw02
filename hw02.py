# Name: Letha Pierson
# Partners: N/A
# Resources used: w3schools, 
# Task 1.1:
#  Complete the function "read_two_ints" below:
def read_two_ints():
    """Read two integers and return them."""
    a = int(input("Enter a number:"))
    b = int(input("Enter a number:"))
    return a, b
    # ADD a Docstring for this function
    # the return shown below is a placeholder to make sure this runs
    # TODO: complete the function instead of the line shown below
   

 
# Task 2.1:
#  Complete the function "compute_multadd" below:
def compute_multadd(a, b):
    """Multiply and divide two numbers."""
    answer = (a * b) / (a + b)
    print("mult result:", a * b)
    print("add result:", a + b)
    return answer
    
    # ADD a Docstring for this function
    # the pass shown below is a placeholder to make sure this runs
    # TODO: complete the function instead of the line shown below
    

# Task 3.1:
#  Complete the function "print_fancy" below:
def print_fancy(a, b, ab_multadd):
    """Print the values in a fancy format."""

    print("****************")
    print("RESULTS:")
    print("first number:", a)
    print("second number:", b)
    print("multadd result:", ab_multadd)
    print("****************")
    
    # ADD a Docstring for this function
    # the pass shown below is a placeholder to make sure this runs
    # TODO: complete the function instead of the line shown below
    

def main ():
    # ADD a Docstring for this function
    # Task 1.2:
    
    """read_two_ints()"""
    x, y = read_two_ints()
    #  Add one line below to call read_two_ints (note that it returns two values)
    #  the call should provide no arguments
    #  store the returned values into two variables: x and y

    # TODO: add your call instead of this line
    

    # Task 2.2:
    #  Add one line below to call multadd (note that it returns one value)
    xy_multadd = compute_multadd(x, y)
    
    #  the call should provide the arguments x, and y you obtained above;
    #  store the returned value in a variable called xy_multadd

    # TODO: add your call instead of this line

    # Task 3.2:
    #  Complete The line below to call print_fancy
    print_fancy(x, y, xy_multadd)
    
    #  the call should provide the arguments x, y, and xy_multadd you obtained above;

    # TODO: add your call instead of this line


    # Do not modify this final print statement
    print("The End")

# Do not modify these two lines
if __name__ == "__main__":
    main()

