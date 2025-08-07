# Start with an official Python image
FROM python:3.7-alpine

# Set the working directory inside the container
WORKDIR /code

# Copy and install requirements first (for caching)
COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt

# Copy the rest of your application code
COPY . .

# Define the command to run your app
CMD [ "flask", "run", "--host=0.0.0.0" ]