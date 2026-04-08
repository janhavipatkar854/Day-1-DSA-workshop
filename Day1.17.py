char = 'G'
ascii_val = ord(char)

if char.isupper():
    status = "Uppercase"
elif char.islower():
    status = "Lowercase"
else:
    status = "not a letter (e.g., a number or symbol)"

print(f"Character: '{char}' | ASCII: {ascii_val} | Type: {status}")