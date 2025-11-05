#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import pickle
from fastapi import FastAPI
from pydantic import BaseModel
import sklearn


# Input schema 
class Lead(BaseModel):
    lead_source: str | None = None
    number_of_courses_viewed: int | float | None = None
    annual_income: float | None = None

# Load pipeline
# with open("pipeline_v1.bin", "rb") as f:
#     pipeline = pickle.load(f)  # make_pipeline(DictVectorizer(), LogisticRegression)
    
with open("pipeline_v2.bin", "rb") as f:   # <- use v2
    pipeline = pickle.load(f)

app = FastAPI(title="Lead Scoring Service")

# Health
@app.get("/")
def root():
    return {"status": "ok"}

# Predict
@app.post("/predict")
def predict(lead: Lead):
    record = lead.model_dump(exclude_none=True)
    proba = float(pipeline.predict_proba([record])[0, 1])
    return {"probability": proba}

