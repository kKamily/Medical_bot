FROM python:3.13-slim

RUN useradd --create-home --shell /bin/bash app

WORKDIR /app
COPY requirements.txt /app

RUN pip install --no-cache-dir -r requirements.txt


#COPY . /app

RUN chown -R app:app /app
#RUN chmod -R 777 /app/core/sessions

USER app
CMD [ "python", "-m", "core"]
