from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import requests
from .models import ChatHistory


def index(request):
    # Optional: load last 10 chat messages
    recent_chats = ChatHistory.objects.order_by('-timestamp')[:10]
    return render(request, 'core/index.html', {'chats': reversed(recent_chats)})

def main(request):
    return render(request, 'core/main.html')


@csrf_exempt
def ai_chatbot(request):
    if request.method == 'POST':
        user_msg = request.POST.get('userInputValue', '').strip()
        if not user_msg:
            return JsonResponse({'message': 'Please enter a message.'})

        try:
            # OpenRouter API call
            headers = {
                "Authorization": "Bearer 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",
                "Content-Type": "application/json"
            }

            data = {
                "model": "gpt-3.5-turbo",
                "messages": [
                    {"role": "system", "content": "You are Shadow, an intelligent desktop assistant created by Joel Amos Philip. Be concise and helpful."},
                    {"role": "user", "content": user_msg}
                ]
            }

            response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=data)
            if response.status_code == 200:
                ai_reply = response.json()['choices'][0]['message']['content']

                # Save chat to DB
                ChatHistory.objects.create(user_message=user_msg, ai_response=ai_reply)

                return JsonResponse({'message': ai_reply})
            else:
                return JsonResponse({'message': f"Error: {response.text}"})
            
        except Exception as e:
            return JsonResponse({'message': f"Error occurred: {str(e)}"})

    return JsonResponse({'message': 'Invalid request method'})
