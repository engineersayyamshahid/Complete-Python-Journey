# The match-case statement is used to compare a value against multiple cases. It works like the switch statement in languages such as C, C++, and Java.
# It was introduced in Python 3.10.
day = 3

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid Day")
        
def http_status(status):
    match status:
        case 200:
            return "ok"
        case 400:
            return "Not Found"
        case 500:
            return "Internal Server Error"
        case _:
            return "Unknown Status"
        
print(http_status(200))