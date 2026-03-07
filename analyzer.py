import threading

def analyze_part(text, part_number):

    
    words = text.split()
    print(f"Part {part_number}: {len(words)} words")

def analyze_file(filename):
    
    try:
      
        with open(filename, "r", encoding="utf-8") as f:
            text = f.read()

      
        if not text.strip():
            print("Warning: Empty File!")
            return

        print(f"TEXT LENGTH: {len(text)}")
        print("TEXT CONTENT:\n" + text + "\n")

       
        size = len(text) // 4
        parts = [
            text[:size],
            text[size:2*size],
            text[2*size:3*size],
            text[3*size:]
        ]

        threads = []
       
        for i, part in enumerate(parts, start=1):
            t = threading.Thread(target=analyze_part, args=(part, i))
            threads.append(t)
            t.start()

    
        for t in threads:
            t.join()

        print("\nAnalysis completed successfully!")

    except FileNotFoundError:
        print(f"Error: File'{filename}' not Existed")
    except Exception as e:
        print(f"An error occurred: {e}")