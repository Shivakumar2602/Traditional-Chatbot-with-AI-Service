"""
Connecting to Azure Text Analytics service for simple sentiment evaluation
Analyzing two example texts and printing sentiment results and confidence scores
"""

import os
import warnings
warnings.filterwarnings('ignore')
from azure.core.credentials import AzureKeyCredential
from azure.ai.textanalytics import TextAnalyticsClient

# Defining configuration for bot and Azure service
class BotConfig:
    # Setting bot port
    PORT = 3978
    # Getting app id from environment
    APP_ID = os.environ.get("MicrosoftAppId", "")
    # Getting app password from environment
    APP_PASSWORD = os.environ.get("MicrosoftAppPassword", "")
    # Setting Azure endpoint
    ENDPOINT_URI = "https://t6language.cognitiveservices.azure.com/"
    # Setting Azure API key
    API_KEY = os.environ.get(
        "MicrosoftAPIKey",
        "BSl4jrXKs4D5igjsleJIt6MtKAaKCWoxtVLY4Lt624DB2ufbHzypJQQJ99CFACYeBjFXJ3w3AAAaACOGQdCk"
    )

    @classmethod
    def validate(cls):
        # Checking if API key exists
        if not cls.API_KEY:
            raise ValueError("Azure API key missing")
        # Checking if endpoint exists
        if not cls.ENDPOINT_URI:
            raise ValueError("Azure endpoint missing")

# Validating configuration
BotConfig.validate()

# Creating Azure credentials
credential = AzureKeyCredential(BotConfig.API_KEY)
# Creating text analytics client
client = TextAnalyticsClient(endpoint=BotConfig.ENDPOINT_URI, credential=credential)

# Defining function to analyze sentiment
def analyze_sentiment(texts):
    # Sending texts to Azure for analysis
    try:
        results = client.analyze_sentiment(texts)
        # Printing sentiment for each text
        for i, doc in enumerate(results):
            # Showing document number
            print(f"Document {i + 1}")
            # Showing sentiment result
            print(f"Sentiment {doc.sentiment}")
            # Showing confidence scores
            print(f"Positive {doc.confidence_scores.positive} Neutral {doc.confidence_scores.neutral} Negative {doc.confidence_scores.negative}")
            # Adding separator
            print("-" * 40)
    except Exception as e:
        # Showing error if it occurs
        print(f"Error occurred {e}")

# Creating two example texts
texts_to_analyze = [
    "I am very happy with the service",
    "The new update is confusing and slow"
]

# Calling sentiment analysis function
analyze_sentiment(texts_to_analyze)