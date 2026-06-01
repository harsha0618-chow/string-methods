Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#len()
a="codegnan"
len(a)
8
b="python course"
len(b)
13
c=""
len(c)
0
d" "
SyntaxError: invalid syntax
d=" "
len(d)
1
#count
a="twinkle twinkle little star"
a.count("twinkle")
2
a.count("l")
4
a.count("k")
2
a.count(" ")
3
#find a string
a="python"
a.find("h")
3
a.find("n")
5
b="hello"
b.find("l")
2
a.find("k")
-1
#escape sequences
#\n->new line
#\t->tab space
a="name\nmailid\tmobileno"
print(a)
name
mailid	mobileno
b="name:madhu\nmailid:madhukrsna9@gmail.com\t:9059821409"
print(b)
name:madhu
mailid:madhukrsna9@gmail.com	:9059821409
#replace
a="wait until you succeed"
a.replace("wait","work")
'work until you succeed'
#upper()
a="code"
a.upper()
'CODE'
#lower()
b="PYTHON"
b.lower()
'python'
c="madhu"
c.capitalize()
'Madhu'
d="python course"
d.title()
'Python Course'
e="i am in class"
e.upper()
'I AM IN CLASS'
#conditions
a="hello"
a.isupper()
False
a.islower()
True
a.isdigit()
False
a.isalpha()
True
b="hello world"
b.isalpha()
False
c="hello world"
>>> c.isalpha()
False
>>> d="23456"
>>> d.isdigit()
True
>>> a="madhu123"
>>> a.isalnum()
True
>>> b="madhu@123"
>>> b.isalnum()
False
>>> c="java"
>>> c.startswith("j")
True
>>> c.startswith("k")
False
>>> c.endswith("a")
True
>>> #strio\p()
>>> #strip()
>>> #lstrip(),rstrip()
>>> a="      madhu         "
>>> a.strip()
'madhu'
>>> a.lstrip()
'madhu         '
>>> a.rstrip()
'      madhu'
>>> #split()
>>> a="python java c c++"
>>> a.split()
['python', 'java', 'c', 'c++']
>>> b="pythonjava"
>>> b.split()
['pythonjava']
>>> c="i am learning python course"
>>> c.split()
['i', 'am', 'learning', 'python', 'course']
>>> d="ml      ai"
>>> d.split()
['ml', 'ai']
