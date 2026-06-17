#Student: Darren Kersey
#Quiz 1

#Question 1
scores = [88, 72, 95, 61, 79]
for x in scores:
    if (x >= 75):
    	print(x)

#Question 2
student = {'name': 'Alice', 'age': 24, 'grade': 'A'}
for key, value in student.items():
    print(key, value)

#Question 3
def classify_score(number):
    if number >= 60:
        print('Pass')
    else: print('Fail')

score = input()
score = float(score)
classify_score(score)82

#Question 4
names = ["Carlos", "Beth", "Diana"]
grades = [91, 85, 78]
student = {}
for k, v in zip(names,grades):
    student[k] = v
print(student)

#Question 5
total = 0
numbers = [3, 7, 2, 8, 5]
for x in numbers:
	if x > 4:
		total = total + x
print(total)

#The final value of total (i.e. 0+7+8+5) is 20. Only the numbers 7, 8, and 5 were
#added since they are the only numbers greater than 4 in the list of numbers.
