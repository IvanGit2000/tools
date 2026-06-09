import os
from typing import Any

# ! Top-Down func definitions
# Тут сейчас будем переделывать.
def simple_search(
        path: str, query: str, time_stamp: int | None = None, time_now: float | None = None
) -> list[str]:

    matches = []
    for address, dirs, files in os.walk(path):
        for file in files:  # file: str
            if query not in file:
                continue

            full_path = os.path.join(address, file)  # Формируем полный путь к файлу
            if should_add_file(full_path, time_stamp, time_now):
                matches.append(full_path)

    return matches 


def should_add_file(full_path, time_stamp, time_now) -> bool:

    if os.path.islink(full_path):  # Если симлинк пропускаем
        return False

    if time_stamp:  # Если есть временной диапазон проаеряем
        return time_now - os.path.getctime(full_path) < time_stamp
    
    return True