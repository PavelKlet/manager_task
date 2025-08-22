FROM python:3.11

WORKDIR /usr/src

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

RUN pip install --upgrade pip
RUN apt-get update && apt-get install -y libpq-dev gcc && apt-get install -y postgresql-client
COPY . /usr/src

RUN pip install -r requirements.txt
CMD ["alembic", "upgrade", "head"]