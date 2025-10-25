FROM python:3.13-slim

# Set working directory inside container
WORKDIR /app

# Copy app code into container
COPY app.py /app

# Install Flask
RUN pip install flask

# Expose port 5000
EXPOSE 5000

# Run the Flask app
CMD ["python", "app.py"]
