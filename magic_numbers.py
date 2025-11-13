# by Kami Bigdely 
# REFACTORED:
# 1. Replaced the magic number 8.9875517923*1e9 with the
#    symbolic constant COULOMBS_CONSTANT.
# 2. Used 'Extract Function' to separate the two different
#    parts of the program (force calculation and even/odd check)
#    into their own functions for better modularity.
# 3. Created a main() function to run the program.

# 1. Symbolic constant replaces the magic number
# (Using scientific 'e' notation is cleaner)
COULOMBS_CONSTANT = 8.9875517923e9

def calculate_electric_force():
    """
    Gets input from the user and calculates the
    electric force between two point charges.
    (This is the extracted 'First Section')
    """
    print("--- Electric Force Calculator ---")
    q1 = int(input('Enter a value of charge q1: '))
    q2 = int(input('Enter a value of charge q2: '))
    # Also fixed typo "be10tween" from original
    distance = int(input("Enter the distance between two charges: "))
    
    # The formula is now readable using the named constant
    force = COULOMBS_CONSTANT * q1 * q2 / (distance**2)
    print ("Electric Force between q1 and q2 is: ", force, "Newton")

def check_even_or_odd():
    """
    Gets a number from the user and checks if it's even or odd.
    (This is the extracted 'Second Section')
    """
    print("\n--- Even/Odd Number Checker ---")
    num = int(input('Enter an integer number: '))
    
    # The number 2 here is not truly "magic" but fundamental
    # to the definition of 'even', so it's left as-is for clarity.
    if num % 2 == 0:
        print(num, "is an even number.")
    else:
        print(num, "is an odd number.")

def main():
    """Main function to run the program."""
    calculate_electric_force()
    check_even_or_odd()

if __name__ == "__main__":
    main()