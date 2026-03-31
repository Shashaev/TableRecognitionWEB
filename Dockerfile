FROM python:3.13-slim AS build

WORKDIR /app

COPY requirements/prod.txt requirements/prod.txt

RUN python3 -m pip install --user -r requirements/prod.txt

FROM python:3.13-slim AS prod

WORKDIR /app

COPY --from=stage1 /root/.local /root/.local
COPY src src

EXPOSE 7860

CMD [ "python3", "src/main.py" ]