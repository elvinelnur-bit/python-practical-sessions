scores = {"Ali": 85,
          "Nigar": 92,
          "Tural": 78
          }
highest_score = 0

best_student = " "

for name, score in scores.items():
    if score > highest_score:
        highest_score = score
        best_student = name
print(best_student, highest_score)