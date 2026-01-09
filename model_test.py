import requests
import os


from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GROQ_API_KEY")
url = "https://api.groq.com/openai/v1/models"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

response = requests.get(url, headers=headers)



data = response.json()

import pandas as pd
model_df = pd.DataFrame(data["data"])
model_df["is_public"] = model_df.apply(is_public_model, axis=1)


print(model_df)