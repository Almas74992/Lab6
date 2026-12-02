fin = open('mailbox.txt', 'r')
lines = fin.readlines()
fout = open('output11.txt', 'w')

versions = []

for line in lines:
    if 'Cyrus ' in line:
        words = line.split()
        for word in words:
            if word.startswith('v') and '.' in word:
                version = word.rstrip(');')
                if version not in versions:
                    versions.append(version)

versions.sort()

for version in versions:
    print(version)
    fout.write(version + '\n')

fin.close()
fout.close()