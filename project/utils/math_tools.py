def add(a, b):
    return a + b

def average(numbers):
    total = sum(numbers)
    return total / len(numbers)


#Bonus Challange
if __name__ == "__main__":
    print("Running math_tools directly")
    print("add(2, 3) =", add(2, 3))
    print("average([10, 20, 30]) =", average([10, 20, 30]))


#Explanation(Bonus Challenge)
#When a file is run directly, Python sets __name__ to "__main__", so the code inside the if __name__ == "__main__": block runs.
#When the file is imported from another file(like main.py), __name__ becomes the module name(utils.math_tools), so the code inside the block does not run.
