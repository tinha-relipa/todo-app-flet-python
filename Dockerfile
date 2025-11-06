FROM python:3.9-slim

WORKDIR /app

# Copy only requirements first to leverage Docker cache
COPY packages.txt .
COPY pyproject.toml .

# Install dependencies
RUN pip install --no-cache-dir -r packages.txt

# Copy the rest of the application
COPY . .

# Set the environment variable for Flet web mode
ENV FLET_SERVER_PORT=8080
ENV FLET_WEB_ONLY=true

# Expose the port the app runs on
EXPOSE 8080

# Command to run the application
CMD ["python", "src/main.py"]