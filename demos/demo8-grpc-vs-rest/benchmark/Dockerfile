FROM python:3.11-slim
WORKDIR /app
RUN pip install grpcio grpcio-tools

COPY benchmark/benchmark.py .

# Generate proto stubs at startup, then run benchmark
CMD ["sh", "-c", "python -m grpc_tools.protoc -I/proto --python_out=. --grpc_python_out=. /proto/user.proto && python benchmark.py rest-server grpc-server"]
