FROM python:3.6-slim

RUN mkdir -p /opt/calc
WORKDIR /opt/calc
COPY requires ./
RUN pip install -r requires

# Modificaciones para la actividad 

COPY app/ ./app/
ENV FLASK_APP=app/api.py
EXPOSE 5000
CMD ["flask", "run", "--host=0.0.0.0"]

