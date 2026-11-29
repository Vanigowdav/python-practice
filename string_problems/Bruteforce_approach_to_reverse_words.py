# 1. List Comprehension
def reverseWords(s):
    words = s.split(".")
    words = words[::-1]
    result = [words[i] for i in range(len(words)) if words[i] != ""]
    return ".".join(result)

s = ".van.gowda.is.super.."
print(reverseWords(s))

# 2.Manual list and strings 
def reverseWords(s):
    words = s.split(".")
    words = words[::-1]
    result = []
    for i in range(len(words)):
        if words[i] != "":
            result.append(words[i])
    return ".".join(result)
print(reverseWords(".gorilla..acts.as..a.human.."))

# 3. Using filter method 
class Solution:
    def reverseWords(self ,s):
        words = s.split(".")
        result = list(filter(None, words))
        return ".".join(result[::-1])
print(reverseWords("Never..give.up.in..your....life"))     #Be careful when the input contains 0 as an integers since it is falsy value filter may exclude it so use that time list comprehension

# 4.using reverse function  (Best way)
def reverseWords(s):
    words = [word for word in s.split(".") if word]
    result = reversed(words)
    return ".".join(result)

print(reverseWords("Your.are..born.to.achieve.....so don't.stop.your.learning."))