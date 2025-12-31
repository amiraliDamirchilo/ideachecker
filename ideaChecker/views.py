from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from openai import OpenAI


def home(request):
    return render(request, "home.html")


client = OpenAI(
    base_url="https://ai.liara.ir/api/6955770d94b5458c499a29bd/v1",
    api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJrZXkiOiI2OTU1Nzc1NTQxODlkM2FjMmRjYjg0YmYiLCJ0eXBlIjoiYWlfa2V5IiwiaWF0IjoxNzY3MjA4Nzg5fQ.vxzjYVtem1_2kPNWas46WrWaqm-XSDh3pclAPG1V7t8"
)

SYSTEM_PROMPT = (
    "Analyze everything you receive deeply. "
    "Think with maximum rigor, accuracy, and intellectual power. "
    "Examine all aspects carefully and return the best possible answer."
)

@csrf_exempt
def ask_ai(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST only"}, status=405)

    try:
        data = json.loads(request.body)
        prompt = data.get("prompt", "").strip()

        if not prompt:
            return JsonResponse({"error": "Empty prompt"}, status=400)

        completion = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ]
        )

        return JsonResponse({
            "answer": completion.choices[0].message.content
        })

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
