fin = open('mailbox.txt', 'r')
lines = fin.readlines()
fout = open('output13.txt', 'w')

message_ids = []

for line in lines:
    if line.startswith('Message-ID: '):
        message_id = line.split('Message-ID: ')[1].strip()
        if message_id not in message_ids:
            message_ids.append(message_id)

message_ids.sort()

for message_id in message_ids:
    print(message_id)
    fout.write(message_id + '\n')

fin.close()
fout.close()