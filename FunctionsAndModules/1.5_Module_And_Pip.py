#Two Types of modules in python

#build in modules -> https://docs.python.org/3/py-modindex.html
#External Modules


import math,sys

import os

import mymodule

import requests

print(math.sqrt(16))

print(sys.version)


mymodule.hello()


r = requests.get("https://www.google.com")

print(r.text)





