# Types Definitions
n : int = 5
name : str = "Sayyam"

def sum(a : int,b : int)->int:
    return a+b

print(sum(21,21))

# Advance

from typing import list, Tuple, Dict, Union
# list of integers
numbers : list[int] = [1,2,3,4]

# Tuple of a string and integer
person : Tuple[int,str] = ("Alice",30)

# Dictionary with string keys and integers value
scores : Dict[str,int] = {"Ali":30,"Sham":32}

# Union type for variable that can hold multiple types
identifier: Union[int,str] = "IS123"
identifier = 23432

# These annotations help in making the code self-documenting and allow developers to understand the data structures used at a glance