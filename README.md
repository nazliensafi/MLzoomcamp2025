ML Zoomcamp — Assignment 5: Deploying Machine Learning Models

This repository contains my work for Assignment 5 of the Machine Learning Zoomcamp
 course.
The goal of this assignment is to package, serve, and deploy a machine learning model using FastAPI and Docker.

Overview

The assignment builds on a lead-scoring model that predicts the probability a lead will convert.
I used a pre-trained pipeline (provided by the course) and deployed it as a REST API using FastAPI and Uvicorn, packaged inside a Docker container.

A5/
│
├── app.py               # FastAPI app serving the model
├── pyproject.toml       # Project dependencies
├── Dockerfile           # Docker setup (based on agrigorev/zoomcamp-model:2025)
├── pipeline_v1.bin      # (optional) local version of model
└── README.md            # This file

Model Details

The base Docker image agrigorev/zoomcamp-model:2025 already includes:

Python 3.13.5 (slim-bookworm)

Pre-trained model pipeline_v2.bin

My FastAPI app loads the model and exposes a /predict endpoint that accepts JSON input like:

{
  "lead_source": "organic_search",
  "number_of_courses_viewed": 4,
  "annual_income": 80304.0
}


{"probability": 0.993}


Docker
Build the image
docker build -t mlzoomcamp-a5 .
Run the container
docker run --rm -p 8000:8000 mlzoomcamp-a5
Then open your browser at http://127.0.0.1:8000/docs

Key Learnings

Packaging a trained ML pipeline for inference

Serving a model using FastAPI

Containerizing applications with Docker

Using a prebuilt base image to simplify deployment
