import re
from datetime import datetime

dates = []

with open('mailbox.txt', 'r') as fin:
    for line in fin:
        if line.startswith('Date:'):
            match = re.search(r'\d{1,2} \w{3} \d{4}', line)

            if match:
                date = datetime.strptime(match.group(), '%d %b %Y')

                if date not in dates:
                    dates.append(date)

dates.sort()

with open('output.txt', 'w') as fout:
    for date in dates:
        text = date.strftime('%b') + ' ' + str(date.day) + ', ' + str(date.year)
        print(text)
        fout.write(text + '\n')