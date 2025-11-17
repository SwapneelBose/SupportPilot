import csv
import argparse
import json
from src.agents.base_llm import LLMClient


class Evaluator:
    def __init__(self):
        self.judge = LLMClient("gemini-2.0-flash")

    def load_results(self, path):
        rows = []
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(row)
        return rows

    def judge_reply(self, ticket, field="final_reply"):
        prompt = f"""
You are an unbiased evaluation LLM. Evaluate the support agent's response.

Rate each from 1–10:

- helpfulness
- tone/empathy
- accuracy
- completeness

Then return ONLY a JSON object:
{{
  "helpfulness": int,
  "tone": int,
  "accuracy": int,
  "completeness": int,
  "overall": int
}}

Ticket:
Subject: {ticket['subject']}
Body: {ticket['body']}

Support Reply:
{ticket[field]}
"""

        result = self.judge.complete(prompt)
        return result

    def evaluate(self, csv_path: str):
        data = self.load_results(csv_path)

        print(f"\n=== Running Evaluation on {len(data)} tickets ===\n")

        all_scores = []

        for t in data:
            print(f"Evaluating Ticket {t['id']}...")
            score_raw = self.judge_reply(t)
            print(f"Score raw LLM output:\n{score_raw}\n")

            # Clean JSON output
            cleaned = (
                score_raw
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )

            try:
                score_dict = json.loads(cleaned)
                all_scores.append(score_dict)
            except Exception as e:
                print("JSON parse error:", e)
                print("Cleaned text was:", cleaned)
                continue

        if not all_scores:
            print("No valid scores were parsed. Exiting.")
            return

        avg = {
            "helpfulness": sum(s["helpfulness"] for s in all_scores) / len(all_scores),
            "tone": sum(s["tone"] for s in all_scores) / len(all_scores),
            "accuracy": sum(s["accuracy"] for s in all_scores) / len(all_scores),
            "completeness": sum(s["completeness"] for s in all_scores) / len(all_scores),
            "overall": sum(s["overall"] for s in all_scores) / len(all_scores),
        }

        print("\n=== Evaluation Summary ===")
        print(avg)
        return avg


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_path")
    args = parser.parse_args()

    evaluator = Evaluator()
    evaluator.evaluate(args.csv_path)


if __name__ == "__main__":
    main()
