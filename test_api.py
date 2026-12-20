
import requests

URL = "http://127.0.0.1:8000/shorten"

for i in range(200):
    original_url = f"https://example.com/page/{i}"

    response = requests.post(
        URL,
        params={"org_url": original_url}
    )

    print(i + 1, response.status_code, response.text)

print("Finished sending 200 requests!")
