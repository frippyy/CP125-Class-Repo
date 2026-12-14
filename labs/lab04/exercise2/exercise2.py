# Lab 04 Exercise 2: Judges' Final Score

def calculate_final_score(score_list):
    if len(score_list) < 3:
        return 0

    score_list.remove(min(score_list))
    score_list.remove(max(score_list))

    return sum(score_list) / len(score_list)
