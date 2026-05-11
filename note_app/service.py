import requests
from rest_framework.decorators import api_view


def checker(text_message, language):
    data = {"text": text_message, "language": language}

    result = requests.post(url="https://api.languagetool.org/v2/check", data=data)

    final_result = result.json()
    issues = []
    for match in final_result["matches"]:
        message = match["message"]
        replacement = match["replacements"]

        if not replacement or message == "":
            continue
        res = [message, replacement]
        issues.append(res)
    return issues
