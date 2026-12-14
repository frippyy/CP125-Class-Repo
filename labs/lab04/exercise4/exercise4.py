# Lab 04 Exercise 4: Class Rep Election
def count_votes(votes, candidate_num):
    candidate_votes = [0] * candidate_num
    for i in votes:
        candidate_votes[i-1] += 1
    return candidate_votes

def has_majority(votes, candidate_num):
    votes = count_votes(votes, candidate_num)
    for i in votes:
        if i > (sum(votes) / 2):
            return True
    return False
