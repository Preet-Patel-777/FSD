import os

parts_dir = 'parts'
output_file = 'index.html'

files = [
    'part1_head.html',
    'part2_unit1.html',
    'part3_unit2.html',
    'part4_unit3.html',
    'part5_footer_js.html'
]

with open(output_file, 'w', encoding='utf-8') as out:
    for f in files:
        path = os.path.join(parts_dir, f)
        with open(path, 'r', encoding='utf-8') as inp:
            out.write(inp.read())
            out.write('\n')

print(f'Combined {len(files)} parts into {output_file}')
# Get file size
size = os.path.getsize(output_file)
print(f'Total size: {size:,} bytes ({size/1024:.1f} KB)')
