# TableRecognitionWEB

TableRecognitionWEB — обёртка над [TableRecognitionAPI](https://github.com/Shashaev/TableRecognitionAPI), сделанная с помощью [Gradio](https://www.gradio.app/). Она предоставляет возможности по распознаванию таблиц на изображениях.

## Запуск проекта

### Ограничение по ресурсам

Для запуска желательными являются следующие требования:
- Свободное место на диске: 15 ГБ
- Оперативная память: 8 ГБ

### Что нужно для запуска?

- [Git](https://git-scm.com/downloads)
- [Docker](https://www.docker.com/)

### Запуск через Docker

- Клонирование репозитория
```bash
git clone https://github.com/Shashaev/TableRecognitionWEB.git
cd TableRecognitionWEB
```

- Запуск проекта
```bash
sudo docker compose up
```

После запуска приложение будет доступно по [ссылке](http://127.0.0.1:7860/).