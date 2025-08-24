# 1.

student = {
    "name":"ramu",
    "age":19,
    "address":"calicut",
    "phone":123456789,
    "course":"python",
    "duration":6,
    "totalmark":100
}



print(student["name"])
print(student["age"])


# 2.

students = [
    {
        "name":"ramu",
        "age":19,
        "address":"calicut",
        "phone":123456789,
        "course":"python",
        "duration":6,
        "totalmark": 100
    },
    {
        "name": "somu",
        "age": 20,
        "address":"calicut",
        "phone":123456789,
        "course":"php",
        "duration":3,
        "totalmark":200
    }
]


print(students[1]["age"])
print(students[0]["age"])


# to change the duration of first student to 3
students[0]["duration"] = 3
print(students[0]["duration"])




