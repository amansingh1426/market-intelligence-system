FROM python:3.12-slim
WORKDIR /app
COPY train.py demo.py ./
RUN pip install --no-cache-dir streamlit==1.68.0
EXPOSE 8501
CMD ["streamlit","run","demo.py","--server.address=0.0.0.0"]
