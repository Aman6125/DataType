print("Q1. Create a string with your name and print it")
name = "Aman"
print(name)
print("-" * 40)

print("Q2. Find the length of 'Hello World'")
s = "Hello World"
print(len(s))
print("-" * 40)

print("Q3. Slice first 3 characters from 'Python Programming'")
s = "Python Programming"
print(s[:3])
print("-" * 40)

print("Q4. Convert 'hello' to uppercase")
s = "hello"
print(s.upper())
print("-" * 40)

print("Q5. Replace 'apple' with 'orange'")
s = "I like apple"
print(s.replace("apple", "orange"))
print("-" * 40)

print("Q6. Create a list from 1 to 5")
lst = [1, 2, 3, 4, 5]
print(lst)
print("-" * 40)

print("Q7. Append 10 to the list")
lst = [1, 2, 3, 4]
lst.append(10)
print(lst)
print("-" * 40)

print("Q8. Remove number 3 from the list")
lst = [1, 2, 3, 4, 5]
lst.remove(3)
print(lst)
print("-" * 40)

print("Q9. Access second element in the list")
lst = ['a', 'b', 'c', 'd']
print(lst[1])
print("-" * 40)

print("Q10. Reverse the list")
lst = [10, 20, 30, 40, 50]
lst.reverse()
print(lst)
print("-" * 40)

print("Q11. Create a tuple")
t = (100, 200, 300)
print(t)
print("-" * 40)

print("Q12. Access second-to-last element in tuple")
t = ('red', 'green', 'blue', 'yellow')
print(t[-2])
print("-" * 40)

print("Q13. Find minimum in tuple")
t = (10, 20, 5, 15)
print(min(t))
print("-" * 40)

print("Q14. Find index of 'cat'")
t = ('dog', 'cat', 'rabbit')
print(t.index("cat"))
print("-" * 40)

print("Q15. Check if 'kiwi' is in tuple")
t = ('apple', 'banana', 'orange')
print("kiwi" in t)
print("-" * 40)

print("Q16. Create a set")
s = {'a', 'b', 'c'}
print(s)
print("-" * 40)

print("Q17. Clear all elements from set")
s = {1, 2, 3, 4, 5}
s.clear()
print(s)
print("-" * 40)

print("Q18. Remove element 4 from set")
s = {1, 2, 3, 4}
s.remove(4)
print(s)
print("-" * 40)

print("Q19. Union of two sets")
s1 = {1, 2, 3}
s2 = {3, 4, 5}
print(s1 | s2)
print("-" * 40)

print("Q20. Intersection of two sets")
s1 = {1, 2, 3}
s2 = {2, 3, 4}
print(s1 & s2)
print("-" * 40)

print("Q21. Create a dictionary")
d = {"name": "John", "age": 25, "city": "Delhi"}
print(d)
print("-" * 40)

print("Q22. Add new key-value pair")
d = {'name': 'John', 'age': 25}
d["country"] = "USA"
print(d)
print("-" * 40)

print("Q23. Access value of key 'name'")
d = {'name': 'Alice', 'age': 30}
print(d["name"])
print("-" * 40)

print("Q24. Remove key 'age'")
d = {'name': 'Bob', 'age': 22, 'city': 'New York'}
del d["age"]
print(d)
print("-" * 40)

print("Q25. Check if key 'city' exists")
d = {'name': 'Alice', 'city': 'Paris'}
print("city" in d)
print("-" * 40)

print("Q26. Create list, tuple, and dictionary")
lst = [1, 2, 3]
tup = (4, 5, 6)
d = {"a": 1, "b": 2}
print(lst)
print(tup)
print(d)
print("-" * 40)

print("Q27. Create random list, sort it")
import random
lst = random.sample(range(1, 101), 5)
lst.sort()
print(lst)
print("-" * 40)

print("Q28. Print element at third index")
lst = ["a", "b", "c", "d", "e"]
print(lst[3])
print("-" * 40)

print("Q29. Combine two dictionaries")
d1 = {"a": 1}
d2 = {"b": 2}
d = d1 | d2
print(d)
print("-" * 40)

print("Q30. Convert list to set")
lst = ["apple", "banana", "apple"]
print(set(lst))
print("-" * 40)
