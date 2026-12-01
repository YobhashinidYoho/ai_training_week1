from utils.math_tools import add, average

marks = [60, 75, 90]

print("add(10, 20) = ", add(10, 20))
print("average of marks = ", average(marks))


#I would use conda when my project needs non-Python dependencies(like c or c++ libraries), because conda can install them along with Python packages, byt venv and pip cannot.
#I would use conda when different projects need different Python versions, since conda can create an environment with the exact Python version I choose.
#I would use conda for data science and machine learning work(numpy, pandas, etc.), while venv is enough for small, simple projects.