Password Strength Checker (Python)
A Python-based password strength checker that evaluates passwords based on length, character diversity, and complexity. It provides a strength rating (Weak, Moderate, Strong) along with feedback on missing requirements.

Features


Checks minimum password length (8 characters)


Detects:


Uppercase letters


Lowercase letters


Numbers


Special characters




Classifies password strength:


Weak


Moderate


Strong




Provides feedback on missing components


Uses a function-based design



How It Works
The program:


Validates password length


Checks for different character types


Assigns a score based on:


Length


Character variety




Determines password strength


Returns strength and feedback



Example Usage
Input:
Enter the password: abc123
Output:
Password Strength: Weak
Issues:


Missing uppercase


Missing symbol



Input:
Enter the password: Abc@1234
Output:
Password Strength: Strong
No issues found

Tech Stack


Python


Concepts used:


Functions


Loops


Conditional statements


String methods (isupper, islower, isdigit, isalnum)





Project Structure
password-strength-checker/
│── main.py
│── README.md

How to Run


Clone the repository:
git clone https://github.com/your-username/password-strength-checker.git


Go to the project folder:
cd password-strength-checker


Run the program:
python main.py



Future Improvements


Add a graphical interface


Build a web version


Suggest stronger passwords


Add common password checks



Author
Pruthvi Raj