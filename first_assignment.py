
#this function is to see if each side line can create a valid or invalid triangle
def triangle_validator(a, b, c): # this is the function name 
   # A plus B must be greater than C,
   # A plus C must be greater than B,
   # B plus C must be greater than A 
   #A valid triangle must satisfy the triangle inequality theorem:
    return (
        a + b > c and
        a + c > b and
        b + c > a)
    

def main(): # Main function to run the program
 

    print("Enter the lengths of the three sides of a triangle:")
    a = float(input("side a: "))
    b = float(input("side B: "))
    c = float(input("Side C: "))
 # Call the triangle_validator function and check the result
    if triangle_validator(a, b, c):
        print("\n true, the side are a valid triangle.")
    else:
        print("\n false, the sides are not a valid triangle.")

# This ensures the program runs only when executed directly (not imported as a module)
if __name__ == "__main__":
    main()



