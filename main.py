from exam_engine import *

print("=== Online Examination System ===")

candidate=input("Enter Candidate Name: ")

questions=load_questions()
responses={}

for q in questions:

    print("\n",q["id"],":",q["question"])
    for opt in q["options"]:
        print(opt)

    ans=input("Enter answer (A/B/C/D): ").upper()

    if not validate_answer(ans):
        print("Invalid answer. Skipped.")
        continue

    responses[q["id"]]=ans

result=evaluate_exam(questions,responses)

print("\n===== RESULT SUMMARY =====")
print("Score:",result["score"],"/",result["total"])
print("Percentage:",result["percentage"])
print("Status:",result["status"])

save_result(candidate,result)

print("\nResult saved successfully.")