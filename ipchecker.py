
def isValidIp(ip):
    parts = ip.split(".")

    if len(parts) != 4:
        retuen False
    
    for part in parts:

        if not part.isdigit():
            return False

        if int(part) < 0 or int(part) > 255:
            return False

    
    return True


def is_private(ip):

