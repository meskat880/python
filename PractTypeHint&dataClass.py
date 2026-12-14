

from dataclasses import dataclass
def read_number(filename:str) -> int|None:
    try:
        with open(filename, "r") as f:
            text = f.read()
        num=int(text.strip())
        return num

    except FileNotFoundError:
     print("Sorry,File was not found")
     return None
    except ValueError:
     print("ValueError occured!")
     return None


    

def summarize_scores(scores: list[int]) -> dict[str, float]:
    if not scores:
        return {"count": 0.0, "average": 0.0}

    total = sum(scores)
    avg = total / len(scores)
    return {"count": float(len(scores)), "average": avg}


# read_number(123) 
# summarize_scores(["ten", "twenty"])  //Wrong =>red highlighting from MyPy

# read_number("something.txt")
summarize_scores([90,110,400])



@dataclass
class ScoreSummary:
    count: int
    average: float

def summarize_scores2(scores: list[int]) -> ScoreSummary:
    if not scores:
        return ScoreSummary(count=0, average=0.0)

    return ScoreSummary(count=len(scores), average=sum(scores) / len(scores))
# Notice how count can now stay a true int while average is a float—no awkward float(len(scores)) workaround needed!
print(summarize_scores2(scores=[90,110,400]))
