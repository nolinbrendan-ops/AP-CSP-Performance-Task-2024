import time
import random

question_number = ["1: ", "2: ", "3: ", "4: ", "5: ", "6: ", "7: ", "8: ", "9: ", "10: "]
num_o_problems = len(question_number)

def rand_array(bottom_range, top_range):
    arr = []
    for i in range(10):
        temp = random.randint(bottom_range, top_range)
        arr.append(temp)
    return arr

rand_first_set = rand_array(1, 10)
rand_second_set = rand_array(1, 100)

def calculate(user_input):
    score = 0
    start_time = time.time()
    for i in range(num_o_problems):
        print(question_number[i], end=" ")
        print(rand_first_set[i], end=" ")
        if user_input == "E":
            print("+ ", end=" ")
            correct = rand_first_set[i] + rand_second_set[i]
        if user_input == "H":
            print("* ", end=" ")
            correct = rand_first_set[i] * rand_second_set[i]
        print(rand_second_set[i])
        answer = int(input("Input your answer: "))
        if answer == correct:
            print()
            print("That's Correct!")
            score += 1
        else:
            print()
            print("Nice try!")
    end_time = time.time()
    elapsed_time = end_time - start_time
    if elapsed_time < 25:
        score = score + 1
    print("Time Taken: ", elapsed_time)
    return score

print("Welcome to the timed math quiz!")
print("In this quiz you will be scored on accuracy and time taken.")
print("Try to answer the questions in under 25 seconds to get an extra point!")
print()
user_input = input("Select Difficulty, (E)asy or (H)ard: ")
score = calculate(user_input) * 100 // num_o_problems
print("Your score: " + str(score) + "/110")
if score >= 60:
    print("Congrats! You passed!")
