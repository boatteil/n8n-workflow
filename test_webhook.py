import requests


user_message = "Hi, How are you?"

request_message = {"message": user_message}

url = "https://n8n.sarasai.org/webhook/237e4d82-994e-4d76-94f1-28ff7a623dbc"

response = requests.post(url, json=request_message)

# print(response.status_code)

# print(response.json()[0]["output"])