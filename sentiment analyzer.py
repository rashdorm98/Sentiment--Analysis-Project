from transformers import pipeline
import pandas as pd 

#Load a pre-trained sentiemnt analysis model
print("Loading...")
classifier = pipeline("sentiment-analysis",
                      model="distilbert-base-uncased-finetuned-sst-2-english")

#Test with a simple example
text = "This movie was fantastic"
result = classifier
print(f"Text: {text}")
print(f"Result: {result}")
