
def parse_log(auth.log):
    counts = Counter()
    with open(auth.log) as f:
        for line in f:
            match = PATTERN.search(line)
            
