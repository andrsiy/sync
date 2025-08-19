from concurrent.futures import ThreadPoolExecutor

def write_file(index):
    filename = f"async_2_files/file_{index}.txt"
    with open(filename, "w") as f:
        f.write(str(index))
    print(f"{filename} создан")

if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=10) as executor:
        executor.map(write_file, range(10))
