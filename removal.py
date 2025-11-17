import subprocess
import sys
import time

### Read lines from 'delete_upload.csv' and process them in chunks by default 20,000
def read_and_process_lines(case_number, file='delete_upload.csv', chunk_size=20000):
    print(f"Processing case number: {case_number} / file: {file} / chunk size: {chunk_size}")

    zip_file = f"case{case_number}.zip"
    try:
        with open(file, 'r') as f:
            lines = f.readlines()
            total = int(len(lines)/chunk_size)
            j = 1;
            for i in range(0, total, chunk_size):
                line = lines[i:j*chunk_size]
                file_name = "".join(line).replace("\n"," ")
                #with open('delete_temp.txt', 'w') as fw:
                #    fw.write(file_name)
                print(f"Starting chunk: {i}-{j*chunk_size} / total: {total}")
                command = ["zip", "-urm", zip_file] + file_name.split()
                result = subprocess.run(command, capture_output=True, text=True, check=True)
                print("Command Output:")
                print(result.stdout, '\n')
                j+=1
                time.sleep(10)
    except subprocess.CalledProcessError as e:
        print(f"Error executing command: {e}")
        print(f"Stderr: {e.cmd}")
    except Exception as e:
        print(f"An error has occurred: {e}")

# [case number] [file] [chunk size]
if __name__ == "__main__":
    try:
        chunk_size = int(sys.argv[3])

        read_and_process_lines(sys.argv[1], file=sys.argv[2], chunk_size=chunk_size)
    except ValueError as e:
        print(f"Invalid chunk size provided, using default. Error: {e}")
        read_and_process_lines(sys.argv[1], file=sys.argv[2])