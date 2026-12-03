
import time
import requests
import config

DOCUMENTS = [
    {
        "id": "SEC-2011-CF-TOPIC2",
        "title": "CF Disclosure Guidance Topic No. 2: Cybersecurity",
        "year": 2011,
        "url": "https://www.sec.gov/divisions/corpfin/guidance/cfguidance-topic2.htm",
    },
    {
        "id": "SEC-2018-CYBER-GUIDANCE",
        "title": "Commission Statement and Guidance on Public Company Cybersecurity Disclosures",
        "year": 2018,
        "url": "https://www.sec.gov/files/rules/interp/2018/33-10459.pdf",
    },
    {
        "id": "SEC-2023-CYBER-RULE",
        "title": "Cybersecurity Risk Management, Strategy, Governance, and Incident Disclosure",
        "year": 2023,
        "url": "https://www.sec.gov/files/rules/final/2023/33-11216.pdf",
    },
    {
        "id": "SEC-2000-REG-SP",
        "title": "Privacy of Consumer Financial Information (Regulation S-P)",
        "year": 2000,
        "url": "https://www.sec.gov/files/rules/final/34-42974.htm",
    },
    {
        "id": "SEC-2024-REG-SP-AMENDMENTS",
        "title": "Regulation S-P: Privacy of Consumer Financial Information and Safeguarding Customer Information",
        "year": 2024,
        "url": "https://www.sec.gov/files/rules/final/2024/34-100155.pdf",
    },
]

headers = {"User-Agent": config.SEC_USER_AGENT}      
config.SEC_FOLDER.mkdir(parents=True, exist_ok=True)  

for doc in DOCUMENTS:
    extension = doc["url"].split(".")[-1]          
    file_path = config.SEC_FOLDER / f"{doc['id']}.{extension}"

    if file_path.exists():
        print(f"SKIP  {doc['id']}  (already downloaded)")
        continue

    print(f"GET   {doc['id']} ...")
    response = requests.get(doc["url"], headers=headers, timeout=60)

    if response.status_code != 200:
        print(f"      FAILED: status code {response.status_code}")
        continue

    file_path.write_bytes(response.content)             

    time.sleep(1)                                      
print("\nDone! Files are in:", config.SEC_FOLDER)