def check_password(password):

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    issues = []

    if len(password) < 8 :
        return "Too Short", ["Minimum required length is 8"]

    else:
        score = 1

        for char in password:
            if char.isupper():
                has_upper = True

            if char.islower():
                has_lower = True
            
            if char.isdigit():
                has_digit = True
            
            if not char.isalnum():
                has_special = True

        if not has_upper:
            issues.append("Missing uppercase")
            
        if not has_lower:
            issues.append("Missing lowercase")
            
        if not has_digit:
            issues.append("Missing number")

        if not has_special:
            issues.append("Missing symbol")

        if has_upper:
            score += 1

        if has_lower:
            score += 1

        if has_digit:
            score += 1

        if has_special:
            score += 1
            
        if score <= 2:
            strength = "Weak"
        elif score <= 4:
            strength = "Moderate"
        else:
            strength = "Strong"
        return strength, issues
        



password = input("Enter the password: ")

strength, issues = check_password(password)

print(f"Password strength: {strength}")

if issues:
    print("Issues:")
    for issue in issues:
        print("-", issue)
else:
    print("No issues found")