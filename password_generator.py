import random
import tkinter as tk
from tkinter import ttk, messagebox
import string

# ============================================================================
# CHARACTER SET DEFINITIONS
# ============================================================================
LETTERS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
NUMBERS = "0123456789"
SYMBOLS = "!@#$%^&*()_+-=[]{}|;:,.<>?"
AMBIGUOUS_CHARS = "il1Lo0O"  # Characters that look similar


# ============================================================================
# PASSWORD STRENGTH ANALYZER
# ============================================================================
def analyze_password_strength(password):
    """
    Analyze and return the strength of a generated password.
    
    Args:
        password (str): The password to analyze
    
    Returns:
        tuple: (strength_level, strength_score, feedback)
    """
    score = 0
    feedback = []
    
    # Length check
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if len(password) >= 16:
        score += 1
    
    # Character variety checks
    has_letters = any(c in LETTERS for c in password)
    has_numbers = any(c in NUMBERS for c in password)
    has_symbols = any(c in SYMBOLS for c in password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    
    if has_letters:
        score += 1
    if has_numbers:
        score += 1
    if has_symbols:
        score += 1
    if has_upper and has_lower:
        score += 1
    
    # Determine strength level
    if score >= 7:
        strength = "Very Strong"
        feedback.append("✅ Excellent password strength!")
    elif score >= 5:
        strength = "Strong"
        feedback.append("✅ Good password strength.")
    elif score >= 3:
        strength = "Fair"
        feedback.append("⚠️ Fair password strength.")
    else:
        strength = "Weak"
        feedback.append("❌ Weak password strength.")
    
    if not has_symbols:
        feedback.append("💡 Consider adding symbols for better security.")
    if not has_numbers:
        feedback.append("💡 Consider adding numbers for better security.")
    
    return strength, score, feedback


# ============================================================================
# CORE PASSWORD GENERATION
# ============================================================================
def generate_password(include_letters, include_numbers, include_symbols, length, 
                     exclude_chars="", uppercase_ratio=None):
    """
    Generate a random password based on selected character types and desired length.
    Enforces complexity by guaranteeing at least one character from each selected type.
    
    Args:
        include_letters (bool): Whether to include letters in the password
        include_numbers (bool): Whether to include numbers in the password
        include_symbols (bool): Whether to include symbols in the password
        length (int): The desired length of the password
        exclude_chars (str): Characters to exclude from the password
        uppercase_ratio (float): Ratio of uppercase to lowercase letters (0.0-1.0)
    
    Returns:
        str: A randomly generated password with guaranteed complexity
    """
    # Combine character sets based on user selections
    character_set = ""
    password_chars = []
    
    # Build character set based on selections
    if include_letters:
        letters = LETTERS
        # Apply exclusion filter
        letters = "".join(c for c in letters if c not in exclude_chars)
        character_set += letters
        # Guarantee at least one letter
        if letters:
            password_chars.append(random.choice(letters))
    
    if include_numbers:
        numbers = NUMBERS
        # Apply exclusion filter
        numbers = "".join(c for c in numbers if c not in exclude_chars)
        character_set += numbers
        # Guarantee at least one number
        if numbers:
            password_chars.append(random.choice(numbers))
    
    if include_symbols:
        symbols = SYMBOLS
        # Apply exclusion filter
        symbols = "".join(c for c in symbols if c not in exclude_chars)
        character_set += symbols
        # Guarantee at least one symbol
        if symbols:
            password_chars.append(random.choice(symbols))
    
    # Fill remaining positions with random characters from the combined set
    remaining_length = length - len(password_chars)
    for _ in range(remaining_length):
        if character_set:
            password_chars.append(random.choice(character_set))
    
    # Shuffle to avoid predictable patterns
    random.shuffle(password_chars)
    
    # Generate final password
    password = "".join(password_chars)
    
    return password


def get_password_length():
    """
    Prompt the user to enter a valid password length between 6 and 64.
    
    Returns:
        int: A valid password length
    """
    while True:
        try:
            length = int(input("Enter desired password length (6-64): "))
            if 6 <= length <= 64:
                return length
            else:
                print("❌ Password length must be between 6 and 64. Please try again.")
        except ValueError:
            print("❌ Invalid input. Please enter a valid integer.")


def get_character_types():
    """
    Prompt the user to select which character types to include.
    Ensures at least one type is selected.
    
    Returns:
        tuple: (include_letters, include_numbers, include_symbols) as booleans
    """
    while True:
        print("\nSelect character types to include:")
        
        # Get user input for each character type
        letters_input = input("Include letters? (yes/no): ").strip().lower()
        include_letters = letters_input in ['yes', 'y']
        
        numbers_input = input("Include numbers? (yes/no): ").strip().lower()
        include_numbers = numbers_input in ['yes', 'y']
        
        symbols_input = input("Include symbols? (yes/no): ").strip().lower()
        include_symbols = symbols_input in ['yes', 'y']
        
        # Ensure at least one type is selected
        if not (include_letters or include_numbers or include_symbols):
            print("❌ You must select at least one character type. Please try again.")
            continue
        
        return include_letters, include_numbers, include_symbols


# ============================================================================
# TKINTER GUI APPLICATION
# ============================================================================
class PasswordGeneratorGUI:
    """
    Advanced Tkinter-based GUI for the password generator application.
    Includes all advanced features: complexity, security rules, customization.
    """
    
    def __init__(self, root):
        """
        Initialize the GUI with window setup, controls, and layout.
        
        Args:
            root (tk.Tk): The root Tkinter window
        """
        self.root = root
        self.root.title("🔐 Advanced Password Generator")
        self.root.geometry("700x750")
        self.root.resizable(False, False)
        
        # Configure style
        self.root.configure(bg="#f0f0f0")
        
        # Title Label
        title_label = tk.Label(
            self.root,
            text="Advanced Password Generator",
            font=("Arial", 16, "bold"),
            bg="#f0f0f0",
            fg="#333333"
        )
        title_label.pack(pady=15)
        
        # =====================================================================
        # PASSWORD LENGTH SECTION
        # =====================================================================
        length_frame = tk.Frame(self.root, bg="#f0f0f0")
        length_frame.pack(pady=10, padx=20, fill="x")
        
        length_label = tk.Label(
            length_frame,
            text="Password Length:",
            font=("Arial", 11),
            bg="#f0f0f0"
        )
        length_label.pack(side="left")
        
        self.length_spinbox = tk.Spinbox(
            length_frame,
            from_=6,
            to=64,
            width=10,
            font=("Arial", 11),
            justify="center"
        )
        self.length_spinbox.delete(0, tk.END)
        self.length_spinbox.insert(0, "12")
        self.length_spinbox.pack(side="right", padx=10)
        
        # =====================================================================
        # CHARACTER TYPES SECTION
        # =====================================================================
        types_frame = tk.LabelFrame(
            self.root,
            text="Character Types",
            font=("Arial", 11, "bold"),
            bg="#f0f0f0",
            padx=15,
            pady=10
        )
        types_frame.pack(pady=10, padx=20, fill="x")
        
        self.include_letters = tk.BooleanVar(value=True)
        letters_check = tk.Checkbutton(
            types_frame,
            text="Letters (a-z, A-Z)",
            variable=self.include_letters,
            font=("Arial", 10),
            bg="#f0f0f0"
        )
        letters_check.pack(anchor="w", pady=3)
        
        self.include_numbers = tk.BooleanVar(value=True)
        numbers_check = tk.Checkbutton(
            types_frame,
            text="Numbers (0-9)",
            variable=self.include_numbers,
            font=("Arial", 10),
            bg="#f0f0f0"
        )
        numbers_check.pack(anchor="w", pady=3)
        
        self.include_symbols = tk.BooleanVar(value=True)
        symbols_check = tk.Checkbutton(
            types_frame,
            text="Symbols (!@#$%...)",
            variable=self.include_symbols,
            font=("Arial", 10),
            bg="#f0f0f0"
        )
        symbols_check.pack(anchor="w", pady=3)
        
        # =====================================================================
        # SECURITY OPTIONS SECTION
        # =====================================================================
        security_frame = tk.LabelFrame(
            self.root,
            text="Security & Customization",
            font=("Arial", 11, "bold"),
            bg="#f0f0f0",
            padx=15,
            pady=10
        )
        security_frame.pack(pady=10, padx=20, fill="x")
        
        # Exclude ambiguous characters
        self.exclude_ambiguous = tk.BooleanVar(value=False)
        ambiguous_check = tk.Checkbutton(
            security_frame,
            text="Exclude ambiguous characters (i, l, 1, L, o, 0, O)",
            variable=self.exclude_ambiguous,
            font=("Arial", 10),
            bg="#f0f0f0"
        )
        ambiguous_check.pack(anchor="w", pady=3)
        
        # Exclude specific characters
        custom_exclude_label = tk.Label(
            security_frame,
            text="Exclude specific characters:",
            font=("Arial", 10),
            bg="#f0f0f0"
        )
        custom_exclude_label.pack(anchor="w", pady=3)
        
        self.exclude_entry = tk.Entry(
            security_frame,
            font=("Arial", 10),
            width=30
        )
        self.exclude_entry.pack(anchor="w", padx=20, pady=3)
        
        # =====================================================================
        # GENERATE BUTTON
        # =====================================================================
        generate_button = tk.Button(
            self.root,
            text="Generate Password",
            command=self.generate_and_display,
            font=("Arial", 11, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=30,
            pady=10
        )
        generate_button.pack(pady=15)
        
        # =====================================================================
        # RESULT DISPLAY SECTION
        # =====================================================================
        result_frame = tk.LabelFrame(
            self.root,
            text="Generated Password",
            font=("Arial", 11, "bold"),
            bg="#f0f0f0",
            padx=15,
            pady=10
        )
        result_frame.pack(pady=10, padx=20, fill="x")
        
        self.password_entry = tk.Entry(
            result_frame,
            font=("Arial", 12, "bold"),
            width=38,
            state="readonly",
            relief="solid",
            borderwidth=2
        )
        self.password_entry.pack(side="left", padx=5)
        
        copy_button = tk.Button(
            result_frame,
            text="Copy",
            command=self.copy_to_clipboard,
            font=("Arial", 10, "bold"),
            bg="#2196F3",
            fg="white",
            padx=10,
            pady=5
        )
        copy_button.pack(side="right", padx=5)
        
        # =====================================================================
        # PASSWORD STRENGTH INDICATOR SECTION
        # =====================================================================
        strength_frame = tk.LabelFrame(
            self.root,
            text="Password Strength Analysis",
            font=("Arial", 11, "bold"),
            bg="#f0f0f0",
            padx=15,
            pady=10
        )
        strength_frame.pack(pady=10, padx=20, fill="x")
        
        self.strength_label = tk.Label(
            strength_frame,
            text="Generate a password to see strength analysis",
            font=("Arial", 10),
            bg="#f0f0f0",
            fg="#666666"
        )
        self.strength_label.pack(anchor="w", pady=3)
        
        self.feedback_label = tk.Label(
            strength_frame,
            text="",
            font=("Arial", 9),
            bg="#f0f0f0",
            fg="#333333",
            justify="left"
        )
        self.feedback_label.pack(anchor="w", pady=3)
        
        # =====================================================================
        # STATUS BAR
        # =====================================================================
        status_frame = tk.Frame(self.root, bg="#cccccc", height=2)
        status_frame.pack(fill="x", side="bottom")
        
        self.status_label = tk.Label(
            status_frame,
            text="Ready",
            font=("Arial", 9),
            bg="#cccccc",
            fg="#333333"
        )
        self.status_label.pack(side="left", padx=10, pady=3)
    
    def generate_and_display(self):
        """
        Main handler: Reads GUI inputs, generates password with complexity enforcement,
        and displays the result in the read-only Entry widget with strength analysis.
        """
        # Get password length from Spinbox
        try:
            length = int(self.length_spinbox.get())
            if length < 6 or length > 64:
                messagebox.showerror("Invalid Length", "Password length must be between 6 and 64.")
                self.status_label.config(text="❌ Invalid length")
                return
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid integer for password length.")
            self.status_label.config(text="❌ Invalid input")
            return
        
        # Read the state of the three Checkbuttons
        include_letters = self.include_letters.get()
        include_numbers = self.include_numbers.get()
        include_symbols = self.include_symbols.get()
        
        # Ensure at least one character type is selected
        if not (include_letters or include_numbers or include_symbols):
            messagebox.showwarning("No Selection", "You must select at least one character type.")
            self.status_label.config(text="❌ No character type selected")
            return
        
        # Calculate minimum required length (at least one of each selected type)
        min_required_length = sum([include_letters, include_numbers, include_symbols])
        if length < min_required_length:
            messagebox.showerror(
                "Length Too Short",
                f"Password length must be at least {min_required_length} to include all selected character types."
            )
            self.status_label.config(text="❌ Length too short")
            return
        
        # Build exclusion string
        exclude_chars = ""
        if self.exclude_ambiguous.get():
            exclude_chars += AMBIGUOUS_CHARS
        exclude_chars += self.exclude_entry.get()
        
        # Generate password with complexity enforcement
        try:
            password = generate_password(
                include_letters, 
                include_numbers, 
                include_symbols, 
                length,
                exclude_chars=exclude_chars
            )
            
            # Update the read-only Entry widget with the generated password
            self.password_entry.config(state="normal")
            self.password_entry.delete(0, tk.END)
            self.password_entry.insert(0, password)
            self.password_entry.config(state="readonly")
            
            # Analyze and display password strength
            strength, score, feedback = analyze_password_strength(password)
            
            # Update strength label with color coding
            if strength == "Very Strong":
                strength_color = "#27ae60"  # Green
            elif strength == "Strong":
                strength_color = "#3498db"  # Blue
            elif strength == "Fair":
                strength_color = "#f39c12"  # Orange
            else:
                strength_color = "#e74c3c"  # Red
            
            self.strength_label.config(
                text=f"Strength: {strength}",
                fg=strength_color
            )
            
            self.feedback_label.config(
                text="\n".join(feedback)
            )
            
            # Update status bar
            self.status_label.config(text=f"✅ Password generated successfully (Length: {length}, Strength: {strength})")
            
            # Log success
            print(f"✅ Password generated successfully: {password}")
            print(f"   Length: {length}")
            print(f"   Strength: {strength}")
            print(f"   Includes: {'Letters ' if include_letters else ''}{'Numbers ' if include_numbers else ''}{'Symbols' if include_symbols else ''}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate password: {str(e)}")
            self.status_label.config(text=f"❌ Error: {str(e)}")
            print(f"❌ Error: {str(e)}")
    
    def copy_to_clipboard(self):
        """
        Copy the generated password to the clipboard with confirmation.
        """
        password = self.password_entry.get()
        
        if not password:
            messagebox.showinfo("No Password", "Please generate a password first.")
            self.status_label.config(text="❌ No password to copy")
            return
        
        try:
            # Copy to clipboard using Tkinter's clipboard
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            self.root.update()  # Required for clipboard to work on Windows
            messagebox.showinfo("Success", "✅ Password copied to clipboard!")
            self.status_label.config(text="✅ Password copied to clipboard")
            print(f"✅ Password copied to clipboard: {password}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy to clipboard: {str(e)}")
            self.status_label.config(text=f"❌ Failed to copy: {str(e)}")
            print(f"❌ Error: {str(e)}")


def main():
    """
    Main function to orchestrate the command-line password generation process.
    """
    print("=" * 50)
    print("🔐 Random Password Generator 🔐")
    print("=" * 50)
    
    # Get password length from user
    length = get_password_length()
    
    # Get character types from user
    include_letters, include_numbers, include_symbols = get_character_types()
    
    # Generate the password
    password = generate_password(include_letters, include_numbers, include_symbols, length)
    
    # Analyze password strength
    strength, score, feedback = analyze_password_strength(password)
    
    # Display the result
    print("\n" + "=" * 50)
    print("✅ Your Generated Password:")
    print(f"   {password}")
    print(f"\n📊 Password Strength: {strength}")
    for item in feedback:
        print(f"   {item}")
    print("=" * 50)


def main_gui():
    """
    Launch the advanced GUI version of the password generator.
    """
    root = tk.Tk()
    app = PasswordGeneratorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    # Uncomment the line below to use GUI (default)
    main_gui()
    # Uncomment the line below to use command-line interface
    # main()
