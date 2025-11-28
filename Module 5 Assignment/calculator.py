# ============================================================================
# REQUIREMENT 1: Arithmetic Functions
# ============================================================================

def add(num1, num2):
    """Add two numbers."""
    return num1 + num2


def subtract(num1, num2):
    """Subtract two numbers."""
    return num1 - num2


def multiply(num1, num2):
    """Multiply two numbers."""
    return num1 * num2


def divide(num1, num2):
    """
   শূন্য দিয়ে ভাগ করার নিরাপত্তা দিয়ে দুটি সংখ্যা ভাগ করুন।

Args:
সংখ্যা ১: লভ্যাংশ
সংখ্যা ২: ভাজক

ফেরত:
শূন্য দিয়ে ভাগ করার চেষ্টা করলে ভাগের ফলাফল অথবা ত্রুটি বার্তা
    """
    if num2 == 0:
        return "Error: Cannot divide by zero!"
    return num1 / num2


# ============================================================================
# REQUIREMENT 3: Input Validation Function
# ============================================================================

def get_valid_number(prompt):
    """
    try-except ব্যবহার করে ব্যবহারকারীর কাছ থেকে বৈধ সংখ্যাসূচক ইনপুট পান।

Args:

প্রম্পট: ব্যবহারকারীর কাছে প্রদর্শনের জন্য বার্তা

ফেরত:

বৈধ সংখ্যাসূচক ইনপুট (float)
    """
    while True:
        try:
            user_input = input(prompt)
            number = float(user_input)
            return number
        except ValueError:
            print(f"Invalid input: '{user_input}' is not a valid number. Please try again.")


# ============================================================================
# REQUIREMENT 2: Basic Calculator with User Input (Standalone Functions)
# ============================================================================

def basic_calculator():
    """
    একটি মৌলিক ক্যালকুলেটর যা দুটি সংখ্যা জিজ্ঞাসা করে এবং সমস্ত ফলাফল প্রদর্শন করে।
প্রয়োজনীয়তা ১, ২ এবং ৩ একসাথে প্রদর্শন করে।
    """
    print("\n" + "="*50)
    print("BASIC CALCULATOR")
    print("="*50)
    
    num1 = get_valid_number("Enter the first number: ")
    num2 = get_valid_number("Enter the second number: ")
    
    # Display results in formatted way
    print("\n--- Results ---")
    print(f"{num1} + {num2} = {add(num1, num2)}")
    print(f"{num1} - {num2} = {subtract(num1, num2)}")
    print(f"{num1} * {num2} = {multiply(num1, num2)}")
    
    division_result = divide(num1, num2)
    print(f"{num1} / {num2} = {division_result}")
    print()


# ============================================================================
# REQUIREMENT 5: Object-Oriented Calculator
# ============================================================================

class Calculator:
    """
    একটি ক্যালকুলেটর ক্লাস যা গাণিতিক ক্রিয়াকলাপ এবং একটি মেনু-চালিত ইন্টারফেস প্রদান করে।

বৈশিষ্ট্য:
কোনটিই নয়

পদ্ধতি:

যোগ করুন(সংখ্যা১, সংখ্যা২): দুটি সংখ্যা যোগ করুন
বিয়োগ করুন(সংখ্যা১, সংখ্যা২): দুটি সংখ্যা বিয়োগ করুন
গুণ করুন(সংখ্যা১, সংখ্যা২): দুটি সংখ্যা গুণ করুন
ভাগ করুন(সংখ্যা১, সংখ্যা২): ত্রুটি পরিচালনার মাধ্যমে দুটি সংখ্যা ভাগ করুন
মেনু(): উপলব্ধ ক্রিয়াকলাপ প্রদর্শন করুন
রান(): মেনু-চালিত ক্যালকুলেটরের জন্য প্রধান নিয়ামক লুপ

    """
    
    def add(self, num1, num2):
        """Add two numbers."""
        return num1 + num2
    
    def subtract(self, num1, num2):
        """Subtract two numbers."""
        return num1 - num2
    
    def multiply(self, num1, num2):
        """Multiply two numbers."""
        return num1 * num2
    
    def divide(self, num1, num2):
        """
        শূন্য দিয়ে ভাগ করলে ত্রুটি ব্যবস্থাপনার মাধ্যমে দুটি সংখ্যা ভাগ করুন।

শূন্য দিয়ে ভাগ করার জন্য একটি কাস্টম বার্তা ফেরত পাঠায়।

Args:

num1: Dividend

num2: Divisor

Returns:

ভাগের ফলাফল অথবা কাস্টম ত্রুটি বার্তা
        """
        if num2 == 0:
            return "Error: Cannot divide by zero!"
        return num1 / num2
    
    def menu(self):
        """Display available calculator options."""
        print("\n" + "="*50)
        print("MENU-DRIVEN CALCULATOR")
        print("="*50)
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        print("="*50)
    
    def run(self):
        """
      ক্যালকুলেটরের প্রধান নিয়ন্ত্রক পদ্ধতি।

মেনু প্রদর্শন করে, ব্যবহারকারীর ইনপুট নেয়, ক্রিয়াকলাপ সম্পাদন করে,
এবং ব্যবহারকারী প্রস্থান নির্বাচন না করা পর্যন্ত লুপিং চালিয়ে যায়।
        """
        print("\n" + "="*50)
        print("WELCOME TO THE CALCULATOR")
        print("="*50)
        
        while True:
            # Display menu
            self.menu()
            
            # Get user choice
            choice = input("Enter your choice (1-5): ").strip()
            
            # Check for exit
            if choice == "5":
                print("\nThank you for using the calculator. Goodbye!")
                break
            
            # Validate choice
            if choice not in ["1", "2", "3", "4"]:
                print("Invalid choice. Please enter a number between 1 and 5.")
                continue
            
            # Get two numbers from user
            try:
                num1 = get_valid_number("Enter the first number: ")
                num2 = get_valid_number("Enter the second number: ")
            except KeyboardInterrupt:
                print("\nCalculation cancelled.")
                continue
            
            # Perform the selected operation
            result = None
            operation_symbol = ""
            
            if choice == "1":
                result = self.add(num1, num2)
                operation_symbol = "+"
            elif choice == "2":
                result = self.subtract(num1, num2)
                operation_symbol = "-"
            elif choice == "3":
                result = self.multiply(num1, num2)
                operation_symbol = "*"
            elif choice == "4":
                result = self.divide(num1, num2)
                operation_symbol = "/"
            
            # Display formatted result
            print(f"\nResult: {num1} {operation_symbol} {num2} = {result}\n")


# ============================================================================
# Main Program Entry Point
# ============================================================================

if __name__ == "__main__":
    # Create a Calculator object
    calculator = Calculator()
    
    # Start the calculator by calling the run() method
    calculator.run()
