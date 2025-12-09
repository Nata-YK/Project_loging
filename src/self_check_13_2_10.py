import re
import json
from collections import Counter
from textwrap import indent


def count_emails(import_file:str, output_file:str):
    with open(import_file) as access_file:
        data_from_file = access_file.read()

        pattern = r"\b[\w\.-]+@[\w\.-]+\.\w+\b"
        emails_list = re.findall(pattern,data_from_file)
        domains = Counter(item.split('@')[1] for item in emails_list)
        result = {
         'total_count': len(emails_list), 'domains' : {}}
        for domain, count in domains.items():
            domain_emails = [email for email in emails_list if email.split('@')[1] == domain]
            result['domains'][domain]= {'count': count, 'emails': domain_emails}


    with open(output_file, 'w') as of:
        json.dump(result,of, indent=4)

if __name__ == '__main__':
    count_emails("../logs/access.log", "../news/result.json")
