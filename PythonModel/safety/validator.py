import json

def validate(response):

    try:
        data = json.loads(response)

        required = [
        "department",
        "urgency",
        "reasoning",
        "next_steps",
        "disclaimer"
        ]

        for r in required:
            if r not in data:
                raise ValueError()

        return data

    except:

        return {
        "department":"General Medicine",
        "urgency":"Low",
        "reasoning":"Unable to determine safely.",
        "next_steps":["Consult doctor"],
        "disclaimer":"Not a diagnosis"
        }