📘 End-to-End Build Guide
Batch House Price Prediction – MLOps (Up to CodeBuild CI)
0️⃣ What This Project Is (Context)

Project name: Batch House Price Prediction (MLOps)
Goal: Build a cost-effective, stable MLOps pipeline using batch ML (no real-time endpoints).

What this proves:

GitHub-based ML workflow

Reproducible ML training

SageMaker-compatible code

CI with AWS CodeBuild

Junior-friendly, interview-safe design

1️⃣ Prerequisites (One Time)
Local Machine

macOS / Linux / Windows

Python 3.8+

Git installed

AWS account (free tier is enough)

Verify:

python3 --version
git --version

2️⃣ Create GitHub Repository

Go to GitHub → New Repository

Name:

batch-house-price-mlops


Public repository

Create repo (README optional)

3️⃣ Clone Repository Locally
git clone https://github.com/<your-username>/batch-house-price-mlops.git
cd batch-house-price-mlops


Verify:

pwd

4️⃣ Create Python Virtual Environment (VERY IMPORTANT)

Always isolate dependencies.

python3 -m venv venv
source venv/bin/activate


Prompt should show:

(venv)

5️⃣ Create Project Structure
mkdir data src tests
touch README.md requirements.txt create_dataset.py


Final structure (so far):

batch-house-price-mlops/
├── data/
├── src/
├── tests/
├── create_dataset.py
├── requirements.txt
├── README.md
└── venv/

6️⃣ Add Dependencies (requirements.txt)

Edit file:

nano requirements.txt


Add:

pandas
scikit-learn
joblib


Install:

pip install -r requirements.txt

7️⃣ Create Dataset Script (create_dataset.py)

Purpose:

Download dataset

Split training & batch data

Avoid label leakage

Paste this code:

from sklearn.datasets import fetch_california_housing
import pandas as pd
from sklearn.model_selection import train_test_split

data = fetch_california_housing(as_frame=True)
df = data.frame

df.rename(columns={"MedHouseVal": "price"}, inplace=True)

train_df, batch_df = train_test_split(df, test_size=0.2, random_state=42)

train_df.to_csv("data/train.csv", index=False)
batch_df.drop(columns=["price"]).to_csv("data/batch_input.csv", index=False)

print("✅ Dataset created successfully")


Run:

python create_dataset.py


Verify:

ls data


Expected:

train.csv
batch_input.csv

8️⃣ Training Script (src/train.py)

Purpose:

SageMaker Script Mode training

Save model in SageMaker-required path

Create file:

touch src/train.py
nano src/train.py


Paste:

import os
import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression

TRAIN_DATA_PATH = "/opt/ml/input/data/train/train.csv"
MODEL_DIR = "/opt/ml/model"

def main():
    print("Starting training job...")

    df = pd.read_csv(TRAIN_DATA_PATH)
    X = df.drop(columns=["price"])
    y = df["price"]

    model = LinearRegression()
    model.fit(X, y)

    os.makedirs(MODEL_DIR, exist_ok=True)
    joblib.dump(model, os.path.join(MODEL_DIR, "model.joblib"))

    print("Model saved successfully")

if __name__ == "__main__":
    main()

9️⃣ Batch Inference Script (src/inference.py)

Purpose:

Used by SageMaker Batch Transform

No real-time endpoint

Create file:

touch src/inference.py
nano src/inference.py


Paste:

import io
import joblib
import pandas as pd

def model_fn(model_dir):
    return joblib.load(f"{model_dir}/model.joblib")

def input_fn(request_body, content_type):
    if content_type == "text/csv":
        return pd.read_csv(io.StringIO(request_body))
    raise ValueError("Unsupported content type")

def predict_fn(input_data, model):
    return model.predict(input_data)

def output_fn(predictions, accept):
    if accept == "text/csv":
        return "\n".join(str(p) for p in predictions), accept
    raise ValueError("Unsupported accept type")

🔟 Basic Test (tests/test_training.py)

Purpose:

Prevent CI failures

Ensure critical files exist

Create:

touch tests/test_training.py
nano tests/test_training.py


Paste:

def test_training_script_exists():
    import os
    assert os.path.exists("src/train.py")


Run test:

python -m tests.test_training


(No output = pass)

1️⃣1️⃣ Git Commit (Local Code)
git add .
git commit -m "Add dataset, training, inference scripts and tests"
git push origin main

1️⃣2️⃣ Create CodeBuild Config (buildspec.yml)

Purpose:

Define CI steps

Install dependencies

Run tests

Create file:

touch buildspec.yml
nano buildspec.yml


Paste:

version: 0.2

phases:
  install:
    runtime-versions:
      python: 3.9
    commands:
      - pip install --upgrade pip
      - pip install -r requirements.txt

  build:
    commands:
      - python -m tests.test_training
      - echo "Build successful"

artifacts:
  files:
    - src/**
    - requirements.txt
    - buildspec.yml


Commit:

git add buildspec.yml
git commit -m "Add CodeBuild buildspec for CI"
git push origin main

1️⃣3️⃣ Create AWS CodeBuild Project

AWS Console → CodeBuild

Create project:

Name: batch-house-price-mlops-build

Source:

GitHub → Connect repository

Environment:

Managed image

Amazon Linux 2

Standard image

Compute: Small

Buildspec:

Use buildspec.yml

Logs:

Enable CloudWatch logs

Create project

1️⃣4️⃣ Test CodeBuild

Go to CodeBuild

Click Start build

Verify:

Install phase ✅

Build phase ✅

Tests pass ✅

1️⃣5️⃣ Final Verification Checklist

✅ Repo structure visible on GitHub
✅ buildspec.yml present
✅ Tests passing locally
✅ CodeBuild build successful
