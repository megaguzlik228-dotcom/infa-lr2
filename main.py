from datetime import datetime
from pathlib import Path
from stat import FILE_ATTRIBUTE_READONLY

from PIL import Image, ImageFilter, ImageOps


MEDIA = Path(__file__).resolve().parent / "Lab2_Media"
FILTER = "Фильтр Гаусса + робастная коррекция"


def main():
    name = input("Имя файла: ").strip()
    source = MEDIA / "data" / "input" / name
    status = "Ошибка доступа"

    try:
        if not name or any(char in name for char in "/\\:") or name in (".", ".."):
            raise FileNotFoundError
        attributes = getattr(source.stat(), "st_file_attributes", 0)
        if attributes & FILE_ATTRIBUTE_READONLY:
            raise PermissionError
        with Image.open(source) as image:
            smoothed = image.convert("RGB").filter(ImageFilter.GaussianBlur(2))
    except FileNotFoundError:
        print("Ошибка: Файл не найден")
    except PermissionError:
        print(f"Ошибка: Нет прав на чтение файла {name}. Обратитесь к администратору")
    except OSError:
        print("Ошибка: Не удалось открыть изображение")
    else:
        try:
            result = ImageOps.autocontrast(smoothed, cutoff=2)
            result.save(MEDIA / "data" / "output" / "result.jpg")
        except OSError:
            print("Ошибка: Не удалось сохранить результат")
        else:
            status = "Успешно"
            print("Результат сохранён в Lab2_Media/data/output/result.jpg")

    try:
        with (MEDIA / "logs" / "history.txt").open("a", encoding="UTF-8") as log:
            log.write(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] Файл: {name} | "
                      f"Фильтр: {FILTER} | Статус: {status}\n")
    except OSError:
        print("Ошибка: Не удалось записать журнал")


if __name__ == "__main__":
    main()
