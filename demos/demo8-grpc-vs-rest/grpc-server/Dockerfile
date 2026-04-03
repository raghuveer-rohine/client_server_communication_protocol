FROM python:3.11-slim
WORKDIR /app

# Install gRPC tools and compile proto
RUN pip install grpcio grpcio-tools

# Copy proto and server
COPY proto/user.proto /proto/user.proto
COPY grpc-server/server.py .

# We'll generate stubs at build time via entrypoint
CMD ["sh", "-c", "python -m grpc_tools.protoc -I/proto --python_out=/app --grpc_python_out=/app /proto/user.proto && python server.py"]
