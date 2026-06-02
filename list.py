Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #list[]
>>> a=[3,5.6,"python",8+9j,True,False]
>>> print(a)
[3, 5.6, 'python', (8+9j), True, False]
>>> type(a)
<class 'list'>
>>> b=2.3
>>> type(b)
<class 'float'>
>>> c=[10.4]
>>> type(c)
<class 'list'>
>>> # append to 1 data set only
>>> a=["pavani","monali","munni"]
>>> a.append("sonali"]
SyntaxError: closing parenthesis ']' does not match opening parenthesis '('
>>> a.append("sonali")
>>> a
['pavani', 'monali', 'munni', 'sonali']
>>> a.append("keerthi","honey")
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    a.append("keerthi","honey")
TypeError: list.append() takes exactly one argument (2 given)
>>> a.append(["keerthi","honey"])
>>> a
['pavani', 'monali', 'munni', 'sonali', ['keerthi', 'honey']]
>>> b=["apple","mango"]
>>> b.extend(["grapes","banana"])
>>> b
['apple', 'mango', 'grapes', 'banana']
>>> a=["pink","red","yellow"]
>>> a.insert(0,"blue")
>>> a
['blue', 'pink', 'red', 'yellow']
>>> #index
>>> a=["ml","ds","ai"]
>>> a.copy()
['ml', 'ds', 'ai']
>>> b=a.copy()
>>> b
['ml', 'ds', 'ai']
>>> a
['ml', 'ds', 'ai']
>>> a.index("ai")
2
#sort
a=["yellow","red","pink"]
a.sort()
a
['pink', 'red', 'yellow']
b=[20,2,1,4,45,90,101]
b.sort()
b
[1, 2, 4, 20, 45, 90, 101]
#reverse
a=["rohit","dhoni","kohli"]
a.reverse()
a
['kohli', 'dhoni', 'rohit']
b=[2,1,4,5,8]
b.reverse()
b
[8, 5, 4, 1, 2]
#pop
a=["python","java","dbms"]
a.pop()
'dbms'
a
['python', 'java']
a.pop(1)
'java'
a
['python']
a.pop("python")
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    a.pop("python")
TypeError: 'str' object cannot be interpreted as an integer
a.remove("python")
a
[]
#len() and count()
a=["hello","hii","welcome"]
len(a)
3
b="hello"
len(b)
5
c=["hello"]
len(c)
1
a.count("how")
0
a.("welcome")
SyntaxError: invalid syntax
a.count("welcome")
1
#clear
a.clear()
a
[]
b=[]
b.append("pavani")
b
['pavani']
