# 🔐 Advanced Random Password Generator

A professional Python application for generating secure, randomized passwords with a user-friendly GUI interface.

## Features

### Core Features
- ✅ **Randomization**: Cryptographically random character selection with shuffling
- ✅ **User Input Validation**: Validates password length (6-64) and character type selections
- ✅ **Character Set Handling**: 
  - Letters (uppercase & lowercase)
  - Numbers (0-9)
  - Symbols (!@#$%^&*...)
  - Support for excluding ambiguous characters

### Advanced Features
- ✅ **GUI Design**: Professional Tkinter interface with intuitive layout
- ✅ **Security Rules**: Complexity enforcement guaranteeing at least one character from each selected type
- ✅ **Clipboard Integration**: One-click copy to clipboard with confirmation
- ✅ **Password Strength Analysis**: Real-time strength evaluation with color-coded feedback
- ✅ **Customization**: 
  - Exclude ambiguous characters (i, l, 1, L, o, 0, O)
  - Custom character exclusion
  - Adjustable password length
  - Toggle character types

## Installation

### Requirements
- Python 3.6+
- Tkinter (usually comes with Python)

### Setup
```bash
# Clone the repository
git clone https://github.com/ssam-dev/Random-password-Generator.git

# Navigate to the directory
cd "random  password generator"

# Run the application
python password_generator.py
```

## Usage

### GUI Mode (Default)
Simply run the script:
```bash
python password_generator.py
```

Then:
1. Set desired password length (6-64 characters)
2. Select character types to include
3. (Optional) Enable security options:
   - Exclude ambiguous characters
   - Exclude specific characters
4. Click "Generate Password"
5. Click "Copy" to copy to clipboard

### Command-Line Mode
Edit `password_generator.py` and uncomment the CLI mode at the bottom:
```python
if __name__ == "__main__":
    # main_gui()  # Comment this
    main()  # Uncomment this
```

Then run:
```bash
python password_generator.py
```

## Password Strength Levels

| Strength | Color | Score | Characteristics |
|----------|-------|-------|-----------------|
| Very Strong | 🟢 Green | 7+ | Long password with multiple character types |
| Strong | 🔵 Blue | 5-6 | Good variety and length |
| Fair | 🟠 Orange | 3-4 | Moderate variety |
| Weak | 🔴 Red | <3 | Limited character variety |

## Security Considerations

- **Complexity Enforcement**: Every selected character type is guaranteed to be represented
- **No Predictable Patterns**: Characters are shuffled after generation
- **Ambiguous Character Exclusion**: Reduces confusion between similar-looking characters
- **Custom Exclusion**: Remove characters that might cause issues with specific systems

## GUI Components

### Main Sections
1. **Password Length**: Spinbox to select length (6-64)
2. **Character Types**: Checkboxes for Letters, Numbers, Symbols
3. **Security & Customization**: Options for exclusions
4. **Generate Button**: Creates a new password
5. **Result Display**: Shows generated password with Copy button
6. **Strength Analysis**: Real-time password strength evaluation
7. **Status Bar**: Feedback on actions performed

## Project Structure

```
random password generator/
├── password_generator.py      # Main application
├── README.md                  # Documentation
├── .gitignore                 # Git ignore file
└── LICENSE                    # License file
```

## Example Outputs

### Strong Password
```
Generated: k7@mPqR2xL#9
Strength: Very Strong
Length: 12
Includes: Letters Numbers Symbols
```

### Fair Password
```
Generated: abc123def456
Strength: Fair
Length: 12
Includes: Letters Numbers
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

**Samar** - Oasis Internship Project

## Contributions

Contributions are welcome! Please feel free to submit a Pull Request.

## Contact

For questions or suggestions, please open an issue on GitHub.

---

**Happy Password Generating! 🔐**
