import json

p = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

json_string = json.dumps(p)
print(json_string)
print(type(json_string))
print("=" * 50)

d = json.loads(json_string)
print(d)
print(type(d))