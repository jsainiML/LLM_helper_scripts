import requests
import json

# Configuration
OPENAI_API_KEY = ''
OPENAI_API_URL =  ''

def chat_with_api(message):
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }

    # Payload for the API request
    payload = {
        "model": "gpt-5",  # Changed: use a valid model name like "gpt-4o" 
        "messages": [
            {"role": "user", "content": message}
        ],
        "temperature": 0.7
    }

    try:
        # Send request to the API
        response = requests.post(OPENAI_API_URL, headers=headers, json=payload)

        # Better error handling - show response body for debugging
        if response.status_code != 200:
            try:
                error_detail = response.json()
                return f"Error {response.status_code}: {json.dumps(error_detail, indent=2)}"
            except:
                return f"Error {response.status_code}: {response.text}"

        response.raise_for_status()

        # Parse the response
        response_data = response.json()
        return response_data["choices"][0]["message"]["content"]

    except requests.exceptions.RequestException as e:
        return f"Error: {str(e)}"



def main():
    print("Terminal Chat with GPT (type 'exit' to quit)")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        response = chat_with_api(user_input)
        print(f"GPT: {response}")

if __name__ == "__main__":
    main()
