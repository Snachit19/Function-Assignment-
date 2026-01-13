emails = ['ram.sharma@gmail.com', 'spam@hooya.com', 'virus@malware.net','shyam.kumar@workcorp.com']
blacklist = ('@hooya.com', '@malware.net')
z = list(filter(lambda x: x.endswith(blacklist),emails))
print(z)