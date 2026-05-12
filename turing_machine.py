import time
import sys

class TuringMachine:
    def __init__(self, tape_string, blank_symbol="_"):
        # Initialize tape with input string and add some blank symbols at the end
        self.blank_symbol = blank_symbol
        self.tape = list(tape_string) + [self.blank_symbol] * 5
        self.head_position = 0
        self.current_state = "q0"
        self.steps = 0
        
    def print_state(self, read_symbol, action):
        tape_display = "".join(self.tape)
        # Create a visual indicator for the head position
        head_indicator = " " * self.head_position + "^"
        print(f"Step {self.steps}:")
        print(f"  State:        {self.current_state}")
        print(f"  Read Symbol:  '{read_symbol}'")
        print(f"  Action:       {action}")
        print(f"  Tape Content: {tape_display}")
        print(f"                {head_indicator}")
        print("-" * 30)

    def step(self):
        # Read the symbol under the head
        if self.head_position >= len(self.tape):
            self.tape.append(self.blank_symbol)
        read_symbol = self.tape[self.head_position]
        
        # We will record the transition action to print it
        action = ""
        prev_state = self.current_state

        if self.current_state == "q0":
            if read_symbol.isdigit():
                self.current_state = "q1"
                self.head_position += 1
                action = "Write same, Move Right -> q1"
            else:
                self.current_state = "q_reject"
                action = f"Invalid character '{read_symbol}', expecting Digit -> q_reject"

        elif self.current_state == "q1":
            if read_symbol.isdigit():
                self.current_state = "q2"
                self.head_position += 1
                action = "Write same, Move Right -> q2"
            else:
                self.current_state = "q_reject"
                action = f"Invalid character '{read_symbol}', expecting Digit -> q_reject"

        elif self.current_state == "q2":
            if read_symbol.isalpha() and read_symbol.isupper():
                self.current_state = "q3"
                self.head_position += 1
                action = "Write same, Move Right -> q3"
            else:
                self.current_state = "q_reject"
                action = f"Invalid character '{read_symbol}', expecting Uppercase Letter -> q_reject"

        elif self.current_state == "q3":
            if read_symbol.isalpha() and read_symbol.isupper():
                self.current_state = "q4"
                self.head_position += 1
                action = "Write same, Move Right -> q4"
            else:
                self.current_state = "q_reject"
                action = f"Invalid character '{read_symbol}', expecting Uppercase Letter -> q_reject"

        elif self.current_state == "q4":
            if read_symbol.isdigit():
                self.current_state = "q5"
                self.head_position += 1
                action = "Write same, Move Right -> q5"
            else:
                self.current_state = "q_reject"
                action = f"Invalid character '{read_symbol}', expecting Digit -> q_reject"

        elif self.current_state == "q5":
            if read_symbol.isdigit():
                self.current_state = "q6"
                self.head_position += 1
                action = "Write same, Move Right -> q6"
            else:
                self.current_state = "q_reject"
                action = f"Invalid character '{read_symbol}', expecting Digit -> q_reject"

        elif self.current_state == "q6":
            if read_symbol.isdigit():
                self.current_state = "q7"
                self.head_position += 1
                action = "Write same, Move Right -> q7"
            else:
                self.current_state = "q_reject"
                action = f"Invalid character '{read_symbol}', expecting Digit -> q_reject"

        elif self.current_state == "q7":
            if read_symbol == self.blank_symbol:
                self.current_state = "q_accept"
                action = "End of string reached -> q_accept"
            else:
                self.current_state = "q_reject"
                action = f"Extra characters found '{read_symbol}', expecting end of string -> q_reject"
                
        else:
            # If in accept or reject state, do nothing
            return False

        # Restore prev_state to print it properly as the state during the read
        temp_state = self.current_state
        self.current_state = prev_state
        self.print_state(read_symbol, action)
        self.current_state = temp_state
        self.steps += 1
        
        return True

    def run(self):
        print(f"Starting Turing Machine simulation for input: {''.join(self.tape).replace(self.blank_symbol, '').strip()}")
        print("Format checked: NNLLNNN (N=Digit, L=Uppercase Letter)\n")
        print("-" * 30)
        
        # First print the initial state without any transition action
        self.print_state(self.tape[self.head_position], "Initial State")
        self.steps += 1
        
        while self.current_state not in ["q_accept", "q_reject"]:
            self.step()
            time.sleep(0.1) # small delay for visual effect
            
        print(f"\nFinal Result: {self.current_state.upper().replace('Q_', '')}")
        print("=" * 40)
        print()


def run_tests():
    valid_inputs = ["55AB123", "34TR456", "06AA789", "34ZZ999", "01BC001"]
    invalid_inputs = [
        "5AB123",      # Missing character
        "555AB12",     # Wrong format
        "34A1234",     # Missing letter, extra digit
        "AB34123",     # Wrong format (letters first)
        "34AB12X",     # Letter at the end instead of digit
        "55ab123",     # Lowercase letters
        "55AB1234",    # Extra characters
        "55 AB 123"    # Spaces included
    ]

    print("=== RUNNING VALID TESTS ===")
    for test in valid_inputs:
        tm = TuringMachine(test)
        tm.run()
        
    print("=== RUNNING INVALID TESTS ===")
    for test in invalid_inputs[:5]: # Run 5 invalid tests as requested
        tm = TuringMachine(test)
        tm.run()

def main():
    while True:
        print("\n=== Turing Machine License Plate Recognizer ===")
        print("1. Enter a custom license plate")
        print("2. Run automated test cases")
        print("3. Exit")
        choice = input("Select an option (1-3): ")
        
        if choice == '1':
            plate = input("Enter license plate (e.g. 55AB123): ").strip()
            tm = TuringMachine(plate)
            tm.run()
        elif choice == '2':
            run_tests()
        elif choice == '3':
            print("Exiting...")
            sys.exit(0)
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
