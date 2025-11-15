name= "python programming"
#title() - capitalizes first letter of every word
print(name.title())
print(name.upper())
print(name.lower())

# f-strings f-format 
first_word = "united"
second_word = "states"
concatenated = f"{first_word.title()} {second_word.title()}"
print(concatenated)
print(f"I live in {concatenated.title()}")

#trim() - trim the whitespaces of a string temporarily on both sides
#lstrip() - left strip
#rstrip() - right strip
name=" test "
print(name.strip())
print(name)
trimmed=name.strip()
print(trimmed)

#removeprefix(prefix_to_remove) - removes the specified prefix temporarily unless assigned to a variable
url="http://xyz.com"
print(url.removeprefix('http://'))
#removesuffix(suffix_to_remove) - removes the specified suffix temporarily unless assigned to a variable
file_name="sample.txt"
file_name=file_name.removesuffix('.txt')
print(file_name)