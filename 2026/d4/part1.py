FILENAME = "input.txt"

with open(FILENAME) as infile:
    barcodes = [barcode.strip('\n') for barcode in infile.readlines()]

print(barcodes)

def valid_print(b, c):
    for i in range(c):
        bucket = {b[i + j*c] for j in range((len(b)//c) + 2) if (i+j*c) < len(b)}
        if len(bucket) > 2:
            return False
        elif len(bucket) == 2 and '?' not in bucket:
            return False

    return True

def print_cost(b):
    return min(c for c in range(1, len(b)+1) if valid_print(b, c))

total_cost = sum(print_cost(barcode) for barcode in barcodes)
print(total_cost)
