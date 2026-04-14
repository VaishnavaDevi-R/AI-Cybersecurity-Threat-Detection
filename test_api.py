import requests

url = "http://127.0.0.1:5000/predict"

# Send 77 features (NOT 78)
data = {f"f{i}": float(i) for i in range(77)}

response = requests.post(url, json=data)

print(response.text)