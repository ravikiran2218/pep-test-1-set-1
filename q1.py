def create_paginator(items, pageSize):
    for i in range(0, len(items), pageSize):
        yield items[i:i + pageSize]

# Test
items = [15, 20, 10, 12, 18]
pageSize = 1

for page in create_paginator(items, pageSize):
    print(page)