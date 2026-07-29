# What will be the length of following set s:
# s = set()
# s.add(20)
# s.add(20.0)
# s.add('20') # length of s after these operations?


s = set()
s.add(20)
s.add(20.0)
s.add('20') # length of s after these operations?


print(len(s)) 

#  its give 2 because it will take same number both 20 and 20.0;
