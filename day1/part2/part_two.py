def main() -> None:
    file_path: str = input("Enter File Path: ")
    
    count: dict[str, int] = {}
    with open(file_path, 'r') as file:
        for line in file:
            value: str = line.strip()
            if not value: continue

            if value in count:
                count[value] += 1
            else:
                count[value] = 1

            count = dict(sorted(count.items(), key=lambda item: item[1], reverse=False))

        three_common = [int(k) for k in list(count)[:3]]
        
        multiplied_value: int = three_common[0]
        for i in range(1, len(three_common)):
            multiplied_value *= three_common[i]

        print("final value:", multiplied_value)

if __name__ == "__main__":
    main()
