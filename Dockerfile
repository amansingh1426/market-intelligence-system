FROM python:3.11-slim
WORKDIR /app
COPY train.py demo.py ./
RUN pip install --no-cache-dir streamlit==1.45.1
EXPOSE 8501
CMD ["streamlit","run","demo.py","--server.address=0.0.0.0"]
