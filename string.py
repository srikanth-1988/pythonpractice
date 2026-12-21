#case conversion
name=" srIkanth gOoOd name  "
print(name.upper())  # Output: SRIKANTH GOOD NAME
print(name.lower())  # Output: srikanth good name
print(name.title())  # Output: Srikanth Good Name
print(name.swapcase())  # Output: SRiKANTH GoOoD NAME
print(name.strip())  # Output: srIkanth gOoOd name (removes leading and trailing whitespace)
print(name.find("g"))  # Output: 10 (returns the index of the first occurrence of the substring)
print(name.index("g"))  # Output: 10 (returns the index of the first occurrence of the substring, raises ValueError if not found)
print(name.count("o"))  # Output: 1 (returns the number of occurrences of the substring)
print(name.startswith("sri"))  # Output: False (checks if the string starts with the specified substring)
print(name.endswith("name  "))  # Output: True (checks if the string ends with the specified substring)
print(name.replace("gOoOd", "great"))  # Output:  srIkanth great name   (replaces occurrences of the substring with another substring   )
print(name.split())  # Output: ['srIkanth', 'gOoOd', 'name'] (splits the string into a list of substrings based on whitespace)
print(" ".join(name.split()))  # Output: srIkanth gOoOd name  (joins the elements of an iterable with the string as a separator)
# operators
