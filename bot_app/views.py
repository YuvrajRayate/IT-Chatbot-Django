import json, os, openai
from django.shortcuts import render
from django.http import JsonResponse
from django.views import View
from chatterbot import ChatBot
from chatterbot.ext.django_chatterbot import settings
from chatterbot.conversation import Statement

class ChatbotView(View):
    chatterbot = ChatBot(**settings.CHATTERBOT)
    
    COMPANY = "CodingBit IT Solutions"
    # Added 'contact', 'timing', 'address' to keywords so they aren't blocked
    KEYWORDS = ['software', 'it', 'development', 'nashik', 'codingbit', 'service', 'contact', 'timing', 'address', 'phone', 'email']

    def get(self, request):
        return render(request, 'chat_interface.html')

    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
            user_input = data.get('text', '').strip()
            user_input_lower = user_input.lower()

            # 1. Facts Dictionary
            company_info = {
                "location": "CodingBit IT Solutions is located near Sahyadri Hospital, Hirve Nagar, Dr. Homi Bhabha Nagar, Nashik, Maharashtra 422011.",
                "services": "We provide SEO, Web Development, Mobile App Development, UI/UX Design, and custom software solutions.",
                "contact": "Reach us at +91 9511803947 or email contact@codingbit.com.",
                "timing": "Our office hours are 10:00 AM to 6:00 PM, Monday to Saturday."
            }

            # 2. PRIORITY CHECK: Check these BEFORE the Gatekeeper
            if any(word in user_input_lower for word in ['location', 'address', 'where']):
                return JsonResponse({'text': company_info["location"]})
            
            if any(word in user_input_lower for word in ['service', 'provide', 'seo', 'do you do']):
                return JsonResponse({'text': company_info["services"]})

            if any(word in user_input_lower for word in ['contact', 'phone', 'number', 'email']):
                return JsonResponse({'text': company_info["contact"]})

            if any(word in user_input_lower for word in ['timing', 'open', 'time', 'saturday']):
                return JsonResponse({'text': company_info["timing"]})

            # 3. Domain Gatekeeper (Now has more keywords)
            if not any(word in user_input_lower for word in self.KEYWORDS):
                return JsonResponse({'text': f"I am the {self.COMPANY} assistant. I only handle IT and service-related queries."})

            # 4. Check Database
            local_response = self.chatterbot.get_response(user_input)
            if local_response.confidence > 0.8:
                return JsonResponse({'text': local_response.text})

            # 5. Call Groq AI for everything else
            client = openai.OpenAI(
                api_key=os.environ.get("GROQ_API_KEY"), # This looks for the key in .env
                base_url="https://api.groq.com/openai/v1"
            )
            
            ai_completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "system", 
                        "content": f"You are the expert assistant for {self.COMPANY}. We specialize in SEO and Web Dev in Nashik. Provide a professional one-sentence answer with specific facts."
                    },
                    {"role": "user", "content": user_input}
                ]
            )
            ai_text = ai_completion.choices[0].message.content.strip()
            self.chatterbot.learn_response(Statement(text=ai_text), Statement(text=user_input))

            return JsonResponse({'text': ai_text})

        except Exception as e:
            print(f"Error: {e}")
            return JsonResponse({'text': "I'm having a bit of trouble. Please try again."}, status=500)