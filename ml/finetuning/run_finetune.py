"""Upload JSONL files and start an OpenAI fine-tuning job."""
import os, time
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()
base = os.getenv("OPENAI_BASE_MODEL", "gpt-4o-mini-2024-07-18")

train = client.files.create(file=open("data/processed/train.jsonl", "rb"), purpose="fine-tune")
val = client.files.create(file=open("data/processed/val.jsonl", "rb"), purpose="fine-tune")
job = client.fine_tuning.jobs.create(training_file=train.id, validation_file=val.id, model=base)
print("job:", job.id)

while True:
    job = client.fine_tuning.jobs.retrieve(job.id)
    print(job.status)
    if job.status in ("succeeded", "failed", "cancelled"):
        break
    time.sleep(30)
print("fine-tuned model:", job.fine_tuned_model, "-> put it in .env as FINETUNED_MODEL_ID")
