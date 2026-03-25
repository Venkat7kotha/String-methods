Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #string methods
>>> #length
>>> a="codegnan"
>>> len(a)
8
>>> b="code gnan"
>>> len(b)
9
>>> c=""
>>> len(c)
0
>>> d=" "
>>> len(d)
1
>>> #count
>>> a="twinkle twinkle little star"
>>> count(a)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
>>> a.count("twinkle")
2
>>> a.count(t)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.count(t)
NameError: name 't' is not defined
>>> a.couynt("t")
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    a.couynt("t")
AttributeError: 'str' object has no attribute 'couynt'. Did you mean: 'count'?
>>> a.count("t")
5
>>> a.count(" ")
3
>>> #find a string
>>> a="code"
>>> a.find("d")
2
>>> a.find("e")
3
>>> a.find("a")
-1
a.find("c")
0
a.find("R")
-1
#escape sequences
#\n =new line
#\t =tab space
a="name\n mobileno\t mailid\ncity"
print(a)
name
 mobileno	 mailid
city
a.find("a")
1
a.find("i")
9
d="name\n mobileno\t mailid\ncity\n a1234bieou"
print(d)
name
 mobileno	 mailid
city
 a1234bieou
d.find("a")
1
d.count("a")
3
#replace
a="wait until you succeed"
a.replace("wait","work")
'work until you succeed'
b="wait wait until you succeed"
b.replace("wait","work")
'work work until you succeed'
b.replace("wait","work",1)
'work wait until you succeed'
#upper
a="hello"
a.upper()
'HELLO'

#lower
b="Hi"
b.lower()
'hi'
c="python"
c.upper("p")
Traceback (most recent call last):
  File "<pyshell#50>", line 1, in <module>
    c.upper("p")
TypeError: str.upper() takes no arguments (1 given)
c.capitalize()
'Python'
d="i am in class"
d.title()
'I Am In Class'
d.capitalize()
'I am in class'
d.strip()
'i am in class'
d.islower()
True
\
d.isnumeric()
False
d.endswith("s")
True
d.translate()
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    d.translate()
TypeError: str.translate() takes exactly one argument (0 given)
d.isprintable()
True
a="venkat"
a.isalnum()
True
b="venkat7"
b.isalnum()
True
c="venkat@7"
c.isalnum()
False
d="venkat_7"
d.isalnum()
False
#strip
a="        venkat       "
a.strip()
'venkat'
a.lstrip()
'venkat       '
a.rstrip()
'        venkat'
#split
a="python java c c++"
a.split()
['python', 'java', 'c', 'c++']
#join
a="html","css","js","bs"
"".join(a)
'htmlcssjsbs'
" "join(a)
SyntaxError: invalid syntax
" ".join(a)
'html css js bs'
"k".join(a)
'htmlkcsskjskbs'
a.join()
Traceback (most recent call last):
  File "<pyshell#83>", line 1, in <module>
    a.join()
AttributeError: 'tuple' object has no attribute 'join'
a.join("")
Traceback (most recent call last):
  File "<pyshell#84>", line 1, in <module>
    a.join("")
AttributeError: 'tuple' object has no attribute 'join'
#concatenation
a="python"
b="course"
print(a+b)
pythoncourse
print(a+" "+b)
python course
\
fname="venkat"
lname="praveen"
print(fname+lname)
venkatpraveen
print(fname+" "+lname)
venkat praveen
print(fname.capitalize()+" "+lname.capitalize())
Venkat Praveen
print((fname+" "+lname).title())
Venkat Praveen
#formatting
a=6
b=7
print(a+b)
13
a="3"
b="7"
print(a+b)
37
print("the sum is",a+b)
the sum is 37
a="motu"
b="patlu"
print("hello {}{}".format(a,b))
hello motupatlu
print("hello {} {}".format(a,b))
hello motu patlu
print("hello{}{}".format(a,b))
hellomotupatlu
print("hello {} hello{}".format(a,b))
hello motu hellopatlu
print("hello {}\nhello {}".format(a,b))
hello motu
hello patlu
print(f"hello {a}{b}")
hello motupatlu
print(f"hello {a} {b}")
hello motu patlu
a=3
b=7
print(a*b)
21
c=a*b
print("product is {}".format(c))
product is 21
print(f"product is {c}")
product is 21
print("product is {}".format(a*b))
product is 21
print(f"product is {a*b}")
product is 21
