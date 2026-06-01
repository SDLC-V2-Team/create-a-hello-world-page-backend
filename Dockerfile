FROM python:3.10-slim

WORKDIR /app

# Copy all files to the container
COPY . .

# Expose the port the server runs on
EXPOSE 8000

# Run the server
CMD ["python", "server.py"]