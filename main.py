import os

LINE = "Three weeks in the hallway, still full of sand and dirty socks: I went on holiday, you brought home a storage unit."

def main():
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w', encoding='utf-8').write(LINE + '\n')

if __name__ == '__main__':
    main()
