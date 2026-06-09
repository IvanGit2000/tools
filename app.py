"""Some text

Anothe some text 
And one more some text from Ivan
"""
from tools import *
import time 


def is_palidrome(text: str):
    return text == text[::-1]

print(__doc__)