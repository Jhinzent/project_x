# The first instruction is what image we want to base our container on
# We Use an official Python runtime as a parent image
FROM python:3.10

# The enviroment variable ensures that the python output is set straight
# to the terminal with out buffering it first
ENV PYTHONUNBUFFERED 1
ENV PYTHONDONTWRITEBYTECODE 1

# install psycopg2
#RUN apk update \
#    && apk add --virtual build-essential gcc python3-dev musl-dev \
#   && apk add postgresql-dev \
#    && pip install psycopg2

# create root directory for our project in the container
RUN mkdir /memory_market

# Set the working directory to /music_service
WORKDIR /memory_market

# Copy the current directory contents into the container at /music_service
ADD . /memory_market/

# Install any needed packages specified in requirements.txt
RUN pip install -r requirements.txt

# collect static files
RUN python manage.py collectstatic --noinput

# add and run as non-root user
RUN useradd -m myuser
USER myuser

# run gunicorn
CMD gunicorn memory_market.wsgi:application --bind 0.0.0.0:$PORT