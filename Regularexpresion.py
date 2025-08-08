import re

text = "The rain in Spain falls mainly in the plain. 12345"

# 1. Match any single character except newline
print(re.findall(".", text))  # ['T', 'h', 'e', ' ', 'r', ...]

# 2. Match a digit (0-9)
print(re.findall(r"\d", text))  # ['1', '2', '3', '4', '5']

# 3. Match a non-digit
print(re.findall(r"\D", text))  # ['T', 'h', 'e', ' ', ...]

# 4. Match a word character (a-z, A-Z, 0-9, _)
print(re.findall(r"\w", text))  # ['T', 'h', 'e', 'r', ...]

# 5. Match a non-word character
print(re.findall(r"\W", text))  # [' ', ' ', ' ', ' ', ' ', '.', ' ']

# 6. Match a whitespace character
print(re.findall(r"\s", text))  # [' ', ' ', ' ', ' ', ' ', ' ', ' ']

# 7. Match a non-whitespace character
print(re.findall(r"\S", text))  # ['T', 'h', 'e', 'r', ...]

# 8. Match beginning of string
print(re.findall(r"^The", text))  # ['The']

# 9. Match end of string
print(re.findall(r"plain\.$", text))  # ['plain.']

# 10. Match a specific set of characters
print(re.findall(r"[aeiou]", text))  # ['e', 'a', 'i', ...]

# 11. Match anything except a set of characters
print(re.findall(r"[^aeiou]", text))  # ['T', 'h', ...]

# 12. Match zero or more repetitions
print(re.findall(r"ai*", text))  # ['a', 'ai', 'ai', 'a']

# 13. Match one or more repetitions
print(re.findall(r"ai+", text))  # ['ai', 'ai']

# 14. Match zero or one repetition
print(re.findall(r"ai?", text))  # ['a', 'ai', 'ai', 'a']

# 15. Match exactly n repetitions
print(re.findall(r"\d{2}", text))  # ['12', '34']

# 16. Match at least n repetitions
print(re.findall(r"\d{2,}", text))  # ['12345']

# 17. Match between n and m repetitions
print(re.findall(r"\d{2,4}", text))  # ['1234']

# 18. Grouping
print(re.findall(r"(rain|Spain)", text))  # ['rain', 'Spain']

# 19. Alternation (or)
print(re.findall(r"rain|Spain", text))  # ['rain', 'Spain']

# 20. Escape special characters
print(re.findall(r"\.", text))  # ['.']", text)
