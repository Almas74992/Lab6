fin = open('mailbox.txt', 'r')
lines = fin.readlines()
fout = open('output18.txt', 'w')

shortest = ''

for line in lines:
    line = line.strip()

    if line != '':
        if shortest == '' or len(line) < len(shortest):
            shortest = line

print(shortest)
fout.write(shortest + '\n')

fin.close()
fout.close()