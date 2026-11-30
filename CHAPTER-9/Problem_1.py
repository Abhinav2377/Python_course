#  Write a program to read the text from a given file ‘poems.txtʼ and find out whether it
# contains the word ‘twinkleʼ.

f = open("poem.txt")
content = f.read()
if ("twinkle" in content):
    print("twinkle is present in the content")

else:
    print("twinkle is not present in content")