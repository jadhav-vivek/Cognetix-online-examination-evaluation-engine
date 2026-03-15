import json

QUESTION_FILE = "questions.json"
RESULT_FILE = "results.json"

VALID_OPTIONS = ["A","B","C","D"]

def load_questions():
    with open(QUESTION_FILE,"r") as f:
        data=json.load(f)
    return data["questions"]

def validate_answer(answer):
    return answer.upper() in VALID_OPTIONS

def evaluate_exam(questions, responses):
    score=0
    total=len(questions)

    for q in questions:
        qid=q["id"]
        correct=q["answer"]

        if qid in responses and responses[qid]==correct:
            score+=1

    percentage=(score/total)*100
    status="PASS" if percentage>=40 else "FAIL"

    result={
        "score":score,
        "total":total,
        "percentage":percentage,
        "status":status
    }

    return result

def save_result(candidate,result):
    try:
        with open(RESULT_FILE,"r") as f:
            data=json.load(f)
    except:
        data=[]

    record={
        "candidate":candidate,
        "result":result
    }

    data.append(record)

    with open(RESULT_FILE,"w") as f:
        json.dump(data,f,indent=4)