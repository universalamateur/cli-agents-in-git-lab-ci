# Use an official Python runtime as a parent image
FROM python:3.12-slim-bullseye as builder

# Create a user for the application
RUN adduser --disabled-password --gecos "" appuser

# Switch to the appuser for the rest of the build
USER appuser

# Copy the application code into the container
WORKDIR /usr/src/app
COPY . .

# Install the application dependencies
RUN pip install -r requirements.txt

# Build the application
RUN python setup.py install

# Create a production image
FROM python:3.12-slim-bullseye

# Copy the application code into the container
WORKDIR /usr/src/app
COPY --from=builder /usr/src/app .

# Run the application
CMD ["python", "main.py"]

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Make port 5000 available to the world outside this container
EXPOSE 5000/tcp

# Define environment variable
ENV FLASK_APP=app.py

# Run app.py when the container launches
CMD ["flask", "run", "--host=0.0.0.0"]
