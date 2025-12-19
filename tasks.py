def main():
    file_path = "C:/lab1/sport.txt"

    try:
        with open(file_path, 'r', encoding='ANSI') as file:
            lines = file.readlines()
    except Exception as e:
        print(f"Ошибка: {e}")

    sports_count = {}

    for line_num, line in enumerate(lines):
        if line_num == 0:
            continue

        line = line.strip()
        if not line:
            continue

        parts = line.split('\t')

        if len(parts) >= 4:
            sports = parts[3].strip()

            sport_list = [sport.strip() for sport in sports.split(',') if sport.strip()]

            for sport in sport_list:
                sport = sport.rstrip('.')
                sports_count[sport] = sports_count.get(sport, 0) + 1

    sports_list = sorted(sports_count.items(), key=lambda x: x[1], reverse=True)

    print("Топ-3 самых распространенных видов спорта:")
    for i in range(min(3, len(sports_list))):
        sport, count = sports_list[i]
        print(f"{i + 1}. {sport} - {count} обьектов(а)")

if __name__ == "__main__":
    main()
