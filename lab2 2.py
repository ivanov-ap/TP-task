import requests

class MyFile:
    def __init__(self, path_or_url: str, mode: str):
        self.path_or_url = path_or_url
        self.mode = mode
        self._url_content = None

    def read(self):
        if self.mode == 'read':
            with open(self.path_or_url, 'r', encoding='utf-8') as f:
                for line in f:
                    print(line, end='')
            print()
        else:
            print(f"Wrong mode. Current: \"{self.mode}\"")

    def write(self, text: str):
        if self.mode == 'write':
            with open(self.path_or_url, "w", encoding='utf-8') as f:
                f.write(text)
        elif self.mode == 'append':
            with open(self.path_or_url, "a", encoding='utf-8') as f:
                f.write('\n' + text)
        else:
            print(f"Wrong mode. Current: \"{self.mode}\"")

    def read_url(self):
        if self.mode == 'url':
            response = requests.get(self.path_or_url, timeout=10)
            print(response.text)
        else:
            print(f"Wrong mode. Current: \"{self.mode}\"")

    def write_url(self, output_file: str):
        if self.mode == 'url':
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(requests.get(self.path_or_url, timeout=10).text)
        else:
            print(f"Wrong mode. Current: \"{self.mode}\"")


if __name__ == "__main__":
    print("Файлы")
    try:
        MyFile("C:/lab2/lab.txt", "write").write("привет!")
        print("Запись OK")
        MyFile('C:/lab2/lab.txt', 'read').read()
        MyFile("C:/lab2/lab.txt", "append").write(" еще слова")
        print("Добавление OK")
    except Exception as e:
        print(f"{e}")

    print("\nURL")
    try:
        url_file = MyFile("https://www.google.com/?hl=en", "url")
        url_file.read_url()
        url_file.write_url("C:/lab2/lab1.txt")
        print("Сохранено")
    except Exception as e:
        print(f"{e}")
