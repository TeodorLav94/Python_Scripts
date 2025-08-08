import argparse
import json
import requests

ACCESS_TOKEN = 'CMT0R-q0dcs6i9ZZ0fGmpJ3ocTVnvKX-tFgSt4l8RlQwZbJNzg3QeTfa4o9CL5.GQXokJGV2xRDx6c07e9XUV-1kVrbNeBbYBlYsxgcPMipkWCh8r.xNbLyR5KkCgGWG'
API_BASE_URL = 'https://api.surveymonkey.com/v3'
HEADERS = {
    'Authorization': f'Bearer {ACCESS_TOKEN}',
    'Content-Type': 'application/json'
}

def create_survey(survey_name):
    data = {"title": survey_name}
    response = requests.post(f"{API_BASE_URL}/surveys", headers=HEADERS, json=data)
    response.raise_for_status()
    return response.json()['id']

def create_page(survey_id, page_name):
    data = {"title": page_name}
    response = requests.post(f"{API_BASE_URL}/surveys/{survey_id}/pages", headers=HEADERS, json=data)
    response.raise_for_status()
    return response.json()['id']

def create_question(survey_id, page_id, question_title, description, answers):
    data = {
        "headings": [{"heading": question_title}],
        "family": "single_choice",
        "subtype": "vertical",
        "answers": {
            "choices": [{"text": answer} for answer in answers]
        }
    }
    print(json.dumps(data, indent=2))

    response = requests.post(
        f"{API_BASE_URL}/surveys/{survey_id}/pages/{page_id}/questions", headers=HEADERS, json=data)
    response.raise_for_status()
    return response.json()['id']

def main():
    parser = argparse.ArgumentParser(description="Create a SurveyMonkey survey from a JSON file.")
    parser.add_argument("questions_json", help="Path to the JSON file containing survey questions")
    parser.add_argument("emails_txt", help="Path to the text file containing email addresses")
    args = parser.parse_args()

    # Citește fișierele
    with open(args.questions_json, 'r') as f:
        survey_data = json.load(f)

    with open(args.emails_txt, 'r') as f:
        emails = [line.strip() for line in f if line.strip()]

    survey_name = next(iter(survey_data))
    page_data = survey_data[survey_name]
    page_name = next(iter(page_data))
    questions = page_data[page_name]

    survey_id = create_survey(survey_name)
    page_id = create_page(survey_id, page_name)

    for question_name, question_data in questions.items():
        create_question(
            survey_id,
            page_id,
            question_name,
            question_data.get("Description", ""),
            question_data.get("Answers", [])
        )

    print(f"\nSurvey '{survey_name}' created.")
    print(f"Intended recipients from file: {len(emails)} email(s) listed.")
    print("Collector (link/email) was NOT created due to API permissions.")
    print("To share the survey:")
    print("   1. Go to https://www.surveymonkey.com")
    print("   2. Open your survey")
    print("   3. Click 'Collect Responses' > 'Web Link' to get the shareable URL.")


if __name__ == "__main__":
    main()
