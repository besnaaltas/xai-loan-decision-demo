def loan_decision(income, credit_score, debt):
    score = 0
    reasons = [] 

    if credit_score < 600:
        score -= 2
        reasons.append("Low credit score")
    else:
        score += 2

    if debt > income:
        score -= 1
        reasons.append("High debt level")
    else:
        score += 1

    if income < 3000:
        score -= 1
        reasons.append("Low income")
    else:
        score += 1

    if score < 0:
        return "Loan Rejected", reasons
    else:
        return "Loan Approved", ["Meets all criteria"]

my_income = 5000
my_credit = 700
my_debt = 10000

result, explanation = loan_decision(my_income, my_credit, my_debt)

print("Decision:", result)
print("Reason:", ", ".join(explanation))