# start with a small Linux that has Python 3.12
FROM python:3.12-slim

# work in this folder inside the image
WORKDIR /app

# install the libraries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# add your code and your model
COPY main.py model.joblib ./

# what to run when the container starts
CMD ["fastapi", "run", "main.py", "--port", "8000"]